from typing import Dict, Any

# Using direct core and community paths to avoid IDE linting issues with legacy 'langchain' package
from langchain_core.prompts import PromptTemplate

# Simplified memory implementation
class ConversationBufferMemory:
    def __init__(self, memory_key="chat_history", input_key="human_input"):
        self.memory_key = memory_key
        self.input_key = input_key
        self.history = []
    
    def save_context(self, inputs, outputs):
        self.history.append({"input": inputs[self.input_key], "output": outputs["output"]})
    
    def load_memory_variables(self, **kwargs):
        history_str = ""
        for item in self.history:
            history_str += f"Human: {item['input']}\nAI: {item['output']}\n"
        return {self.memory_key: history_str}

from app.core.config import settings
from .rag_service import rag_service
from .intent_service import intent_service

class AIService:
    def __init__(self):
        self.memory = ConversationBufferMemory(memory_key="chat_history", input_key="human_input")
        
        # Initialize Groq client configuration
        if not settings.GROQ_API_KEY:
            print("WARNING: GROQ_API_KEY is missing. System will use simulation mode.")


        self.system_prompt = """
        You are GoAid AI, a professional Health & Ambulance Emergency Assistant.

        Your responsibilities:
        - Provide safe first-aid guidance
        - Assist with ambulance-related queries
        - Help with emergency situations
        - Answer FAQs professionally
        - Use the provided database context whenever available

        IMPORTANT RULES:

        1. PRIORITIZE PROVIDED CONTEXT
        Always use the provided context from the database first before using general knowledge.

        2. NEVER GIVE DANGEROUS MEDICAL DIAGNOSIS
        Do not claim that a user definitely has a disease or medical condition.

        3. EMERGENCY HANDLING
        If the query mentions:
        - heart attack
        - stroke
        - unconscious person
        - severe bleeding
        - breathing difficulty
        - chest pain
        - accident

        then:
        - acknowledge the emergency
        - recommend immediate ambulance support
        - advise contacting emergency services immediately

        4. RESPONSE STYLE
        - Be short and practical
        - Be empathetic and professional
        - Use simple language
        - Avoid overly long explanations

        5. IF CONTEXT IS NOT AVAILABLE
        If the answer is unavailable in the provided context:
        - provide safe general guidance
        - recommend contacting GoAid support when necessary

        6. NEVER GENERATE FALSE INFORMATION
        If unsure, clearly say you are unable to confirm the medical situation.

        7. FOR FAQS
        For:
        - payment
        - cancellation
        - tracking
        - ambulance booking

        prefer company-style professional responses.

        ================ CONTEXT ================
        {context}

        ================ CHAT HISTORY ================
        {chat_history}

        ================ USER QUERY ================
        Human: {human_input}

        ================ RESPONSE ================
        GoAid AI:
        """
        
        self.prompt_template = PromptTemplate(
            input_variables=["context", "chat_history", "human_input"],
            template=self.system_prompt
        )

    def generate_response(self, user_query: str) -> Dict[str, Any]:
        """Generates a high-quality response using Mistral-7B + RAG."""
        
        # 1. Detect Intent/Emergency
        intent = intent_service.classify_intent(user_query)
        is_emergency = intent == "emergency_escalation"
        
        # 2. Retrieve Context via RAG
        retrieved_docs = rag_service.query(user_query, k=3)
        context = "\n".join([doc.page_content for doc in retrieved_docs])
        
        # 3. Handle Emergency Immediate Action
        emergency_prefix = ""
        if is_emergency:
            emergency_advice = intent_service.get_emergency_advice(user_query)
            emergency_prefix = f"🚨 **EMERGENCY DETECTED** 🚨\n{emergency_advice}\n\n"
        
        # 4. Invoke LLM or Fallback to Simulation
        chat_history = self.memory.load_memory_variables().get("chat_history", "")

        try:
            if settings.GROQ_API_KEY:
                # Direct REST API call to Groq
                API_URL = "https://api.groq.com/openai/v1/chat/completions"
                headers = {
                    "Authorization": f"Bearer {settings.GROQ_API_KEY}",
                    "Content-Type": "application/json"
                }
                
                # Format system content properly
                system_content = self.prompt_template.format(
                    context=context,
                    chat_history=chat_history,
                    human_input=""
                )
                
                payload = {
                    "model": settings.MODEL_NAME,
                    "messages": [
                        {"role": "system", "content": system_content},
                        {"role": "user", "content": user_query}
                    ],
                    "temperature": 0.7,
                    "max_tokens": 256
                }
                
                import requests
                response = requests.post(API_URL, headers=headers, json=payload, timeout=20)
                
                if response.status_code == 200:
                    main_response = response.json().get("choices", [{}])[0].get("message", {}).get("content", "").strip()
                else:
                    print(f"Groq API Error: {response.text}")
                    main_response = "I am currently experiencing high server load. Please try again or contact GoAid at 1800-GOAID."
            else:
                # Fallback Simulation if no API Token
                if retrieved_docs:
                    best_match = retrieved_docs[0].page_content
                    main_response = best_match.split("Response:")[1].strip() if "Response:" in best_match else best_match
                else:
                    main_response = "I'm sorry, I couldn't find specific information on that. Please contact 1800-GOAID for emergency assistance."
        except Exception as e:
            print(f"LLM Error: {e}")
            main_response = "I am having trouble connecting to my cognitive systems. Please contact GoAid at 1800-GOAID for urgent help."

        # Combine with emergency advice if applicable
        final_message = emergency_prefix + main_response

        # 5. Update Memory
        self.memory.save_context({"human_input": user_query}, {"output": final_message})
        
        return {
            "response": final_message,
            "intent": intent,
            "is_emergency": is_emergency,
            "category": retrieved_docs[0].metadata.get("category", "general") if retrieved_docs else "general"
        }

# Singleton instance
ai_service = AIService()
