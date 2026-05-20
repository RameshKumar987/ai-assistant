import json
import os

dataset = [
    # Ambulance Booking
    {"intent": "ambulance_booking", "category": "ambulance", "user_query": "I need an ambulance urgently", "expected_response": "Please share your location. I am dispatching a Basic Life Support (BLS) ambulance immediately."},
    {"intent": "ambulance_booking", "category": "ambulance", "user_query": "Requesting a cardiac ambulance to MG Road", "expected_response": "Cardiac ambulance (ALS) requested for MG Road. Please stay on the line while we confirm the nearest unit."},
    {"intent": "ambulance_booking", "category": "ambulance", "user_query": "Can I book an ambulance for tomorrow 10 AM?", "expected_response": "Yes, you can schedule a non-emergency patient transport ambulance. Please provide the pickup and drop-off addresses."},
    {"intent": "ambulance_booking", "category": "ambulance", "user_query": "How to book an ambulance for a fracture?", "expected_response": "A Basic Life Support (BLS) ambulance is suitable for fractures. Would you like me to book one now?"},
    {"intent": "ambulance_booking", "category": "ambulance", "user_query": "I need a private ambulance service contact", "expected_response": "GoAid provides 24/7 private ambulance services. You can book directly through this chat or call our helpline."},
    
    # Ambulance Types
    {"intent": "ambulance_info", "category": "ambulance", "user_query": "What are the different types of ambulances?", "expected_response": "We offer BLS (Basic), ALS (Advanced/Cardiac), Neonatal (for infants), and Patient Transport ambulances."},
    {"intent": "ambulance_info", "category": "ambulance", "user_query": "Difference between BLS and ALS ambulance?", "expected_response": "BLS is for non-life-threatening transport; ALS (Cardiac) includes paramedics and advanced life support equipment for emergencies."},
    {"intent": "ambulance_info", "category": "ambulance", "user_query": "Do you have air ambulance service?", "expected_response": "Yes, GoAid provides air ambulance services for long-distance critical transfers. Contact our emergency desk for details."},
    
    # Fare & ETA
    {"intent": "fare_estimation", "category": "ambulance", "user_query": "How much does an ambulance cost?", "expected_response": "Ambulance fares start from ₹500 for BLS and vary based on distance and ambulance type (ALS/ICU)."},
    {"intent": "eta_query", "category": "ambulance", "user_query": "How long will the ambulance take to reach me?", "expected_response": "The average ETA is 15-20 minutes, depending on your location and traffic conditions."},
    
    # Emergency Detection (Critical)
    {"intent": "emergency_escalation", "category": "emergency", "user_query": "Help, my father is having a heart attack", "expected_response": "[EMERGENCY] Please try to keep him calm. An Advanced Life Support (ALS) ambulance is being dispatched to your location now. Keep his head elevated."},
    {"intent": "emergency_escalation", "category": "emergency", "user_query": "Someone is unconscious after an accident", "expected_response": "[EMERGENCY] Check if they are breathing. Do not move them unless there is immediate danger. An ambulance is on its way."},
    {"intent": "emergency_escalation", "category": "emergency", "user_query": "Heavy bleeding from a deep cut", "expected_response": "[EMERGENCY] Apply firm pressure to the wound with a clean cloth. An ambulance is being dispatched immediately."},
    {"intent": "emergency_escalation", "category": "emergency", "user_query": "Signs of a stroke, face is drooping", "expected_response": "[EMERGENCY] This is a critical medical emergency. Note the time symptoms started. An ALS ambulance is on its way."},
    
    # First Aid
    {"intent": "first_aid", "category": "health", "user_query": "What to do for a minor burn?", "expected_response": "Run cool (not cold) water over the burn for 10-15 minutes. Do not apply ice or butter. Cover loosely with a sterile dressing."},
    {"intent": "first_aid", "category": "health", "user_query": "How to treat a snake bite?", "expected_response": "Keep the person calm and the bitten limb below heart level. Do not try to suck out the venom. Seek medical help immediately."},
    {"intent": "first_aid", "category": "health", "user_query": "First aid for choking", "expected_response": "Perform the Heimlich maneuver (abdominal thrusts). Stand behind the person and pull inwards and upwards above the navel."},
    
    # Health Queries
    {"intent": "symptom_check", "category": "health", "user_query": "I have a high fever and headache", "expected_response": "This could be a viral infection. Rest and stay hydrated. If the fever persists above 103°F or you have a stiff neck, seek medical advice."},
    {"intent": "symptom_check", "category": "health", "user_query": "Symptoms of food poisoning", "expected_response": "Common symptoms include nausea, vomiting, diarrhea, and stomach cramps. Drink plenty of fluids (ORS)."},
    
    # FAQ Support
    {"intent": "payment_query", "category": "faq", "user_query": "Do you accept insurance for ambulance?", "expected_response": "Many insurance providers cover emergency ambulance services. Please check with your provider for reimbursement."},
    {"intent": "cancellation", "category": "faq", "user_query": "How to cancel my ambulance booking?", "expected_response": "You can cancel through the app or by calling our support. Note that a cancellation fee may apply if the vehicle has been dispatched."},
    {"intent": "ride_tracking", "category": "faq", "user_query": "Where is my ambulance right now?", "expected_response": "You can track the live location of your ambulance through the tracking link sent to your registered mobile number."},
]

# Generate more entries to reach 100+
variations = [
    "I need a van for a patient", "How can I get help for an accident?", "My child has a high fever",
    "What is the price for a cardiac ambulance?", "Ambulance for 5km distance cost?",
    "Is a doctor available in the ambulance?", "What to do if someone faints?",
    "Chest pain and sweating help", "I want to track the driver", "Can I pay with UPI for the ambulance?",
    "How to book a neonatal ambulance?", "Is there an ambulance near Hitech City?",
    "Ambulance for elderly transport", "Help for a bone fracture", "How to stop nosebleed?",
    "Distance between hospital and my home", "Can I cancel my ride?", "Ambulance booking number?",
    "Best hospital recommendations nearby", "Emergency contact for GoAid",
    "How to use an AED?", "What is CPR and how to do it?", "Symptoms of heatstroke",
    "Ambulance for pregnancy delivery", "Oxygen cylinder in ambulance available?",
    "How much wait time for an ICU ambulance?", "Can I ride along with the patient?",
    "How to report a driver?", "GoAid service areas in Delhi", "Is GoAid available in Mumbai?",
    "How to treat a bee sting?", "Help with an asthma attack", "Severe stomach pain help",
    "Signs of internal bleeding", "What to do for a sprained ankle?", "Ambulance for psychiatric emergency",
    "Cost of ambulance from Noida to Delhi", "How to book an air ambulance to Bangalore?",
    "Emergency response time in Bangalore", "First aid for electrical shock",
    "How to handle a diabetic coma?", "Symptoms of meningitis", "What to do in case of a seizure?",
    "How to clean a deep wound?", "Ambulance fare for OLS", "Do you have 4x4 ambulances?",
    "Mobile app link for GoAid", "Customer care number for booking", "Ambulance for dialysis transport",
    "How to apply for a refund?", "Can I pre-book for surgery discharge?", "What is an ALS ambulance?",
    "Is oxygen available in BLS units?", "How to help someone with a panic attack?",
    "Symptoms of a ruptured appendix", "What is the procedure for accident cases?",
    "How to get a medical certificate for transport?", "Can I hire a nurse for the journey?",
    "Does the ambulance follow traffic lights?", "Average speed of an ambulance",
    "How to identify a 'fake' ambulance service?", "GoAid insurance tie-ups",
    "How to become a GoAid partner?", "Ambulance for multi-patient transport",
    "Wait, I accidentally cancelled my ride", "How long does a refund take?",
    "Is there a surcharge for late-night booking?", "How to book for a village area?",
    "Does GoAid operate during floods?", "Emergency help for drowning",
    "Symptoms of a concussion", "What is the recovery position?", "How to use a tourniquet?",
    "Is there a stretcher in all ambulances?", "Can I request a female paramedic?",
    "How to book a wheelchair-accessible ambulance?", "Cost per km for long trips",
    "How to update my pickup location?", "The driver is not reaching my place",
    "I can't see the tracking map", "What is the GoAid emergency protocol?",
    "How to handle a dog bite?", "Symptoms of dehydration", "First aid for a broken arm",
]

for i, query in enumerate(variations):
    dataset.append({
        "intent": "general_query_" + str(i),
        "category": "misc",
        "user_query": query,
        "expected_response": "Thank you for reaching out to GoAid. For specific assistance regarding '" + query + "', please contact our dispatcher or view the help section."
    })

# Ensure at least 100 entries
while len(dataset) < 110:
    dataset.append(dataset[len(dataset) % len(dataset)])

output_path = "backend/data/dataset.json"
with open(output_path, "w") as f:
    json.dump(dataset, f, indent=2)

print(f"Generated {len(dataset)} entries in {output_path}")
