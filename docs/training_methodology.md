# Training & Evaluation Methodology

The GoAid AI Assistant heavily favors **In-Context Learning (Prompt Engineering + RAG)** over traditional **Fine-Tuning**. This approach is selected due to strict compliance requirements in healthcare solutions, where hallucination prevention and easy knowledge-updating (without retraining weights) is critical.

## 1. Zero-Shot Context Injection (RAG)
Instead of backpropagation optimization, the "training" memory of the AI is stored externally in a Vector Database. The methodology follows:
* The LLM operates purely dynamically.
* We provide strict boundary definitions via a tightly engineered **System Prompt**.
* If GoAid updates its ambulance pricing from ₹500 to ₹700, the change is simply updated in a JSON dataset and re-embedded, saving extreme computational fine-tuning costs.

## 2. Intent Heuristics (Deterministic Override)
True critical medical AI cannot rely *solely* on probabilistic text generation. To bypass LLM latency and hallucination on critical matters:
- The system checks predefined keyword vectors (`heart attack`, `accident`, etc.).
- It forcefully prepends a deterministic `🚨 EMERGENCY DETECTED` string before the LLM generates the rest of the supportive context.

## 3. Evaluation & Accuracy Measurement
Accuracy for GoAid AI is not measured in classical Classification metrics (F1-score, Precision), but using **Generative Integrity Evaluation**. We measure accuracy via:
1. **Faithfulness / Hallucination Rate**: Does the AI generate medical claims *not* found in the retrieved context?
2. **Answer Relevancy**: Did the AI address the user's specific concern?
3. **Keyword Matching**: Running a Python automated testing script matching intent escalation output on 100+ simulated conversational datasets.

*Note: For further enterprise maturity, integrating the `ragas` framework is recommended to mathematically score Context Hit Rate during unit testing.*
