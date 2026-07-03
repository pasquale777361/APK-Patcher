// App State
const state = {
    apiKey: localStorage.getItem('venice-api-key') || '',
    model: localStorage.getItem('venice-model') || 'zai-org-glm-5',
    messages: []
};

// DOM Elements
const chatForm = document.getElementById('chat-form');
const userInput = document.getElementById('user-input');
const messagesContainer = document.getElementById('messages');
const chatContainer = document.getElementById('chat-container');
const settingsBtn = document.getElementById('settings-btn');
const settingsModal = document.getElementById('settings-modal');
const closeBtn = document.querySelector('.close-btn');
const apiKeyInput = document.getElementById('api-key');
const modelSelect = document.getElementById('model-select');
const saveSettingsBtn = document.getElementById('save-settings');
const sendBtn = document.getElementById('send-btn');

// Initialize
apiKeyInput.value = state.apiKey;
modelSelect.value = state.model;

if (!state.apiKey) {
    settingsModal.style.display = 'block';
}

// Event Listeners
settingsBtn.onclick = () => settingsModal.style.display = 'block';
closeBtn.onclick = () => settingsModal.style.display = 'none';
window.onclick = (event) => {
    if (event.target === settingsModal) {
        settingsModal.style.display = 'none';
    }
};

saveSettingsBtn.onclick = () => {
    state.apiKey = apiKeyInput.value.trim();
    state.model = modelSelect.value;
    localStorage.setItem('venice-api-key', state.apiKey);
    localStorage.setItem('venice-model', state.model);
    settingsModal.style.display = 'none';
    addMessage('system', 'Settings saved.');
};

chatForm.onsubmit = async (e) => {
    e.preventDefault();
    const text = userInput.value.trim();
    if (!text || !state.apiKey) return;

    userInput.value = '';
    addMessage('user', text);

    await getAIResponse(text);
};

// Functions
function addMessage(role, text) {
    const div = document.createElement('div');
    div.className = `message ${role}-message`;
    div.textContent = text;
    messagesContainer.appendChild(div);
    chatContainer.scrollTop = chatContainer.scrollHeight;

    if (role !== 'system') {
        state.messages.push({ role, content: text });
    }
}

async function getAIResponse(userText) {
    sendBtn.disabled = true;
    const loadingId = 'loading-' + Date.now();
    const loadingDiv = document.createElement('div');
    loadingDiv.id = loadingId;
    loadingDiv.className = 'message assistant-message';
    loadingDiv.textContent = '...';
    messagesContainer.appendChild(loadingDiv);
    chatContainer.scrollTop = chatContainer.scrollHeight;

    try {
        const response = await fetch('https://api.venice.ai/api/v1/chat/completions', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${state.apiKey}`
            },
            body: JSON.stringify({
                model: state.model,
                messages: [
                    { role: 'system', content: 'You are a helpful AI assistant.' },
                    ...state.messages.slice(-10) // Send last 10 messages for context
                ]
            })
        });

        const data = await response.json();
        messagesContainer.removeChild(loadingDiv);

        if (response.ok) {
            const aiText = data.choices[0].message.content;
            addMessage('assistant', aiText);
        } else {
            addMessage('system', `Error: ${data.error?.message || 'Failed to fetch response'}`);
        }
    } catch (error) {
        messagesContainer.removeChild(loadingDiv);
        addMessage('system', `Network Error: ${error.message}`);
    } finally {
        sendBtn.disabled = false;
    }
}
