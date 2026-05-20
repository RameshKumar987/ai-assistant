import re
from typing import Dict, Any

class IntentService:
    EMERGENCY_KEYWORDS = [
        "heart attack", "unconscious", "accident", "severe bleeding", 
        "stroke", "chest pain", "difficulty breathing", "seizure",
        "paralysis", "major burn", "poisoning", "choking"
    ]

    AMBULANCE_KEYWORDS = [
        "book", "need", "ambulance", "booking", "van", "transport", "price", "fare", "cost"
    ]

    FAQ_KEYWORDS = [
        "payment", "track", "cancel", "refund", "receipt", "insurance"
    ]

    def detect_emergency(self, text: str) -> bool:
        """Detects if the query contains life-threatening keywords."""
        text = text.lower()
        for keyword in self.EMERGENCY_KEYWORDS:
            if keyword in text:
                return True
        return False

    def classify_intent(self, text: str) -> str:
        """Classifies the user intent based on keywords."""
        text = text.lower()
        
        if self.detect_emergency(text):
            return "emergency_escalation"
        
        # Check for ambulance booking
        if any(k in text for k in self.AMBULANCE_KEYWORDS):
            return "ambulance_query"
        
        # Check for FAQs
        if any(k in text for k in self.FAQ_KEYWORDS):
            return "faq_query"
        
        # Default to general query (will use RAG)
        return "general_query"

    def get_emergency_advice(self, text: str) -> str:
        """Returns immediate first-aid advice for emergencies."""
        text = text.lower()
        if "heart attack" in text or "chest pain" in text:
            return "Help is on the way. Sit them down, keep them calm, and loosen tight clothing. If they have aspirin and aren't allergic, they should chew it."
        if "bleeding" in text:
            return "Apply firm, direct pressure to the wound with a clean cloth. Do not remove the cloth if it soaks through; add another on top."
        if "unconscious" in text or "faint" in text:
            return "Check for breathing. If breathing, lay them on their side in the recovery position. Do not give them anything to drink."
        return "Please stay calm. Ensure the area is safe and wait for the ambulance dispatcher to provide further instructions."

# Singleton instance
intent_service = IntentService()
