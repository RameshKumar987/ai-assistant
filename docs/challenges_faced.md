# Challenges Faced & Technical Pivots

Throughout the development and execution of the **GoAid AI Emergency Assistant**, multiple system bottlenecks and environmental strictures were addressed. Below is an internal post-mortem of major challenges and how they were mitigated.

## 1. Dropped Hugging Face Inference Availability
**Challenge:** 
During the initial deployment of the backend, the Hugging Face Inference API consistently started throwing `NameResolutionError` and high latency disconnections when attempting to hit `api-inference.huggingface.co`. 

**Solution:** 
The entire LLM integration architecture was successfully isolated and swapped. 
We performed a live hot-swap from HuggingFace (`Mistral-7B-Instruct`) to the robust enterprise-grade **Groq HTTP API** (`llama-3.1-8b-instant`). The system prompt formatting mechanism was refactored efficiently to ensure zero downtime.

## 2. Audio Processing (FFmpeg vs. Windows Paths)
**Challenge:** 
Implementing Voice queries (`openai-whisper` package) locally required heavy OS-level dependencies (`FFmpeg`). This is intrinsically volatile and resource-heavy on restricted Windows environments (typical for internship evaluations or developer machines).

**Solution:** 
Instead of forcing local compute, we leveraged Groq's high-speed Whisper-large-v3 Transcription REST API endpoint. The frontend was rewritten from `webkitSpeechRecognition` to raw `MediaRecorder` Audio WebM packaging, ensuring a clean, API-first strategy that consumes essentially 0 local CPU cycles for Audio-To-Text processing.

## 3. Secret Management on Public Source Control
**Challenge:** 
When pushing the repository to GitHub, the Secret Scanning engines halted the push due to the discovery of leaked `.env.example` placeholder tokens and heavily hardcoded API Keys in `config.py`.

**Solution:** 
A targeted Git remediation sequence was applied using `git filter-branch`. All hardcoded variables were pulled strictly into the `.gitignore` tracked `.env` file natively. The history matrix was overwritten with `--force` and the code is now securely open-source compliant.

## 4. Hallucination Risk During Urgent Crises
**Challenge:** 
LLMs innately suffer from probabilistic confidence in incorrect scenarios, a critical legal danger in healthcare.

**Solution:** 
An intercept filter (`intent_service.py`) was introduced executing RegEx/Sub-string matching strictly overriding LLM responses for crisis tokens ("Heart Attack", "Stroke"), appending deterministic dispatcher guidelines directly into the end payload.
