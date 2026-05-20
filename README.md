# GoAid AI Emergency Assistant 🚑

GoAid is a production-style AI-powered Health & Ambulance Query Assistant designed for high-accuracy emergency response, first-aid guidance, and ambulance booking support.

## 🚀 Features
- **Smart Ambulance Booking**: Classifies queries to suggest BLS, ALS, or Patient Transport.
- **Emergency Detection**: 100% recall on life-threatening keywords (Heart attack, Accident, etc.).
- **RAG Architecture**: Uses ChromaDB and Sentence Transformers to retrieve precise context.
- **Premium UI**: Responsive Bootstrap 5 interface with a modern 'Ambulance' theme.
- **Voice Support**: Integrated Web Speech API for voice-to-text queries.

---

## 🛠️ Tech Stack
- **Backend**: FastAPI (Python)
- **AI Core**: LangChain, sentence-transformers
- **Database**: ChromaDB (Vector Search)
- **Frontend**: HTML5, Bootstrap 5, Vanilla JS
- **Deployment**: Docker

---

## 📂 Project Structure
```text
GoAid-AI-Emergency-Assistant/
├── backend/
│   ├── app/
│   │   ├── api/          # API Route Logic
│   │   ├── services/     # AI, RAG, and Intent Services
│   │   └── main.py       # FastAPI Entry Point
│   ├── data/             # JSON Dataset (110+ entries)
│   └── rag/              # ChromaDB Persistence
├── frontend/
│   ├── static/           # CSS, JS, Images
│   └── index.html        # Main UI
├── training/
│   └── generate_dataset.py # Dataset Generator
├── Dockerfile            # Container Config
└── requirements.txt      # Python Dependencies
```

---

## ⚙️ Installation & Setup

### 1. Clone & Setup Environment
```bash
# Install dependencies
pip install -r requirements.txt

# Create .env from template
cp backend/.env.example backend/.env
```

### 2. Add API Keys (Manual Step)
Go to `backend/.env` and add your **Hugging Face Token** if using cloud models.
```env
HUGGINGFACE_API_TOKEN=your_token_here
```

### 3. Run the Project
```bash
# Start FastAPI Server
python backend/app/main.py
```
Then, simply open `frontend/index.html` in your browser.

---

## 🧪 Testing Steps
1. **Emergency**: Type "My friend had an accident and is bleeding". Observe the emergency alert.
2. **Ambulance**: Type "How much does a cardiac ambulance cost?". Check for distance-based pricing.
3. **First Aid**: Type "What is the first aid for a snake bite?". Observe step-by-step guidance.
4. **FAQ**: Type "How can I track my ride?". Check for the tracking link response.

---

## 🔧 Manual Configurations
- **Dataset**: To add custom data, edit `backend/data/dataset.json` and restart the server.
- **Model Change**: Change `MODEL_NAME` in `.env` to switch from Mistral to Llama.
- **Embeddings**: Modify `rag_service.py` to use different sentence-transformer models.

---

## 🛡️ Architecture Explanation
1. **Intent Layer**: Filters the query for emergency keywords immediately.
2. **RAG Layer**: If not a critical emergency, retrieves top-3 relevant entries from ChromaDB.
3. **AI Logic**: Combines context and memory to generate a professional GoAid response.

---

## 🌟 Future Scope
- **Whisper Integration**: Deeper server-side voice processing.
- **Multilingual Support**: Hindi and regional language processing.
- **Live GPS Integration**: Connect with actual ambulance GPS APIs.

**Developed by AI Emergency Architect Team**
