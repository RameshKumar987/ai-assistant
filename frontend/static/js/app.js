document.addEventListener('DOMContentLoaded', () => {
    const chatMessages = document.getElementById('chatMessages');
    const userInput = document.getElementById('userInput');
    const sendBtn = document.getElementById('sendBtn');
    const voiceBtn = document.getElementById('voiceBtn');
    const clearChat = document.getElementById('clearChat');
    const queryButtons = document.querySelectorAll('.query-btn');

    const API_URL = 'http://ec2-43-204-198-156.ap-south-1.compute.amazonaws.com:8000/chat';

    // Add message to UI
    const addMessage = (text, sender, isEmergency = false) => {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${sender} mb-4`;
        
        let bubbleContent = text;
        if (sender === 'ai' && isEmergency) {
            bubbleContent = `<div class="emergency-alert">${text}</div>`;
        }

        messageDiv.innerHTML = `
            <div class="bubble glass-card p-3 shadow ${isEmergency ? 'border-danger' : ''}">
                ${bubbleContent}
            </div>
        `;
        
        chatMessages.appendChild(messageDiv);
        chatMessages.scrollTop = chatMessages.scrollHeight;
    };

    // Send message to Backend
    const sendMessage = async (text) => {
        if (!text.trim()) return;

        // User message
        addMessage(text, 'user');
        userInput.value = '';

        // Typing indicator
        const typingId = 'typing-' + Date.now();
        const typingDiv = document.createElement('div');
        typingDiv.id = typingId;
        typingDiv.className = 'message ai mb-4';
        typingDiv.innerHTML = `<div class="bubble glass-card p-2 px-3 small italic">GoAid is thinking...</div>`;
        chatMessages.appendChild(typingDiv);

        try {
            const response = await fetch(API_URL, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ message: text })
            });

            const data = await response.json();
            
            // Remove typing indicator
            document.getElementById(typingId).remove();

            // Add AI response
            addMessage(data.response, 'ai', data.is_emergency);
            
            if (data.is_emergency) {
                playEmergencySound();
            }

        } catch (error) {
            console.error('Error:', error);
            document.getElementById(typingId).remove();
            addMessage("I'm having trouble connecting to the medical server. Please check your internet or call 1800-GOAID.", 'ai');
        }
    };

    const playEmergencySound = () => {
        // Optional: Add a subtle alert sound for emergencies
        console.log("Emergency alert triggered!");
    };

    // Event Listeners
    sendBtn.addEventListener('click', () => sendMessage(userInput.value));
    userInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') sendMessage(userInput.value);
    });

    queryButtons.forEach(btn => {
        btn.addEventListener('click', () => sendMessage(btn.getAttribute('data-query')));
    });

    clearChat.addEventListener('click', () => {
        chatMessages.innerHTML = '';
        addMessage("Chat history cleared. How can I help you?", 'ai');
    });

    // Voice Support (Server-Side Whisper STT)
    let mediaRecorder;
    let audioChunks = [];
    let isRecording = false;

    voiceBtn.addEventListener('click', async () => {
        if (!isRecording) {
            try {
                const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
                mediaRecorder = new MediaRecorder(stream);
                audioChunks = [];

                mediaRecorder.ondataavailable = event => {
                    audioChunks.push(event.data);
                };

                mediaRecorder.onstop = async () => {
                    const audioBlob = new Blob(audioChunks, { type: 'audio/webm' });
                    const formData = new FormData();
                    formData.append("audio", audioBlob, "recording.webm");

                    // Show typing indicator
                    const typingId = 'typing-' + Date.now();
                    const typingDiv = document.createElement('div');
                    typingDiv.id = typingId;
                    typingDiv.className = 'message ai mb-4';
                    typingDiv.innerHTML = `<div class="bubble glass-card p-2 px-3 small italic">Transcribing audio...</div>`;
                    chatMessages.appendChild(typingDiv);
                    chatMessages.scrollTop = chatMessages.scrollHeight;

                    try {
                        const response = await fetch('http://ec2-43-204-198-156.ap-south-1.compute.amazonaws.com:8000/api/v1/voice-chat', {
                            method: 'POST',
                            body: formData
                        });

                        document.getElementById(typingId).remove();

                        if (response.ok) {
                            const data = await response.json();
                            const transcript = data.text;
                            if (transcript && transcript.trim()) {
                                userInput.value = transcript;
                                sendMessage(transcript);
                            }
                        } else {
                            alert("Transcription failed. Please check the backend.");
                        }
                    } catch (error) {
                        console.error('Error:', error);
                        document.getElementById(typingId).remove();
                        alert("Could not connect to the voice chat server.");
                    }
                };

                mediaRecorder.start();
                isRecording = true;
                voiceBtn.classList.add('bg-warning');
                voiceBtn.innerHTML = '<i class="fas fa-stop"></i>';
            } catch (err) {
                alert("Microphone access denied or not available. Please allow microphone permissions.");
            }
        } else {
            mediaRecorder.stop();
            isRecording = false;
            voiceBtn.classList.remove('bg-warning');
            voiceBtn.innerHTML = '<i class="fas fa-microphone"></i>';
        }
    });
});
