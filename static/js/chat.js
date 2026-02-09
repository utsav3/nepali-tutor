// Chat state
let conversationHistory = [];

// Handle Enter key press
function handleChatKeyPress(event) {
    if (event.key === 'Enter') {
        sendMessage();
    }
}

// Send message to AI tutor
async function sendMessage() {
    const input = document.getElementById('chatInput');
    const message = input.value.trim();
    
    if (!message) return;
    
    // Add user message to chat
    addMessageToChat(message, 'user');
    
    // Clear input
    input.value = '';
    
    // Add to conversation history
    conversationHistory.push({
        role: 'user',
        content: message
    });
    
    // Show loading indicator
    addMessageToChat('Thinking... 🤔', 'bot', true);
    
    try {
        const response = await fetch('/api/ai/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                message,
                conversation_history: conversationHistory
            }),
            credentials: 'include'
        });
        
        const data = await response.json();
        
        // Remove loading indicator
        const chatMessages = document.getElementById('chatMessages');
        const loadingMessage = chatMessages.lastElementChild;
        if (loadingMessage.classList.contains('loading')) {
            loadingMessage.remove();
        }
        
        // Add bot response
        addMessageToChat(data.response, 'bot');
        
        // Add to conversation history
        conversationHistory.push({
            role: 'assistant',
            content: data.response
        });
        
    } catch (error) {
        console.error('Error sending message:', error);
        
        // Remove loading indicator
        const chatMessages = document.getElementById('chatMessages');
        const loadingMessage = chatMessages.lastElementChild;
        if (loadingMessage.classList.contains('loading')) {
            loadingMessage.remove();
        }
        
        addMessageToChat(
            'Sorry, I had trouble responding. Make sure you have set up your OpenAI API key in the .env file!', 
            'bot'
        );
    }
}

// Add message to chat display
function addMessageToChat(message, sender, isLoading = false) {
    const chatMessages = document.getElementById('chatMessages');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message ${isLoading ? 'loading' : ''}`;
    
    const messageContent = document.createElement('p');
    messageContent.textContent = message;
    
    messageDiv.appendChild(messageContent);
    chatMessages.appendChild(messageDiv);
    
    // Scroll to bottom
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Quick question buttons
function askQuestion(question) {
    document.getElementById('chatInput').value = question;
    sendMessage();
}

// Reset chat
function resetChat() {
    conversationHistory = [];
    const chatMessages = document.getElementById('chatMessages');
    chatMessages.innerHTML = `
        <div class="message bot-message">
            <p>Namaste! 🙏 I'm your Nepali language tutor. Ask me anything about learning Nepali!</p>
        </div>
    `;
}
