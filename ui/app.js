const chatHistory = document.getElementById('chat-history');
const userInput = document.getElementById('user-input');
const sendBtn = document.getElementById('send-btn');
const logList = document.getElementById('log-list');
const fileList = document.getElementById('file-list');
const filePreview = document.getElementById('file-preview');
const fileContent = document.getElementById('file-content');
const closePreview = document.getElementById('close-preview');

// Auto-resize textarea
userInput.addEventListener('input', () => {
    userInput.style.height = 'auto';
    userInput.style.height = userInput.scrollHeight + 'px';
});

// Send Message
async function sendMessage() {
    const command = userInput.value.trim();
    if (!command) return;

    appendMessage('user', command);
    userInput.value = '';
    userInput.style.height = 'auto';

    // Show thinking indicator
    const thinkingId = 'thinking-' + Date.now();
    appendMessage('ai', 'Thinking...', thinkingId);

    try {
        console.log("--- SENDING COMMAND ---");
        console.log("Payload:", { command });

        const response = await fetch('/execute', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ command })
        });

        console.log("--- RESPONSE RECEIVED ---");
        console.log("Status:", response.status);

        const data = await response.json();
        console.log("Response Data:", data);

        // Remove thinking indicator
        const indicator = document.getElementById(thinkingId);
        if (indicator) {
            console.log("Removing indicator:", thinkingId);
            indicator.remove();
        }

        if (data.status === 'processed') {
            console.log("Success: Updating chat with result");
            appendMessage('ai', data.result);
        } else if (data.status === 'need_content') {
            console.log("Need additional content");
            appendMessage('ai', "I need content for this write operation. What should I write?");
        } else {
            console.error("Server returned error status:", data.status);
            appendMessage('ai', "Unexpected response: " + (data.message || "Unknown error"));
        }
    } catch (err) {
        console.error("CRITICAL FETCH ERROR:", err);
        const indicator = document.getElementById(thinkingId);
        if (indicator) indicator.remove();
        appendMessage('ai', "Error connecting to ArmorIQ engine: " + err.message);
    }
}


function appendMessage(role, text, id = null) {
    const msgDiv = document.createElement('div');
    msgDiv.className = `message ${role}-message`;
    if (id) msgDiv.id = id;
    msgDiv.innerHTML = `
        <div class="avatar">${role === 'ai' ? '🛡' : '👤'}</div>
        <div class="bubble">${text}</div>
    `;
    chatHistory.appendChild(msgDiv);
    chatHistory.scrollTop = chatHistory.scrollHeight;
}


sendBtn.addEventListener('click', sendMessage);
userInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
    }
});

// Fetch Logs
async function fetchLogs() {
    try {
        const response = await fetch('/logs');
        const data = await response.json();
        logList.innerHTML = '';
        data.logs.forEach(log => {
            const item = document.createElement('div');
            item.className = 'log-item';
            if (log.includes('BLOCKED') || log.includes('SYSTEM')) item.classList.add('error');
            if (log.includes('EXECUTOR') || log.includes('Allowed')) item.classList.add('success');
            if (log.includes('POLICY')) item.classList.add('warning');
            item.textContent = log;
            logList.appendChild(item);
        });
        logList.scrollTop = logList.scrollHeight;
    } catch (err) {
        console.error("Failed to fetch logs", err);
    }
}

// Fetch Files
async function fetchFiles() {
    try {
        const response = await fetch('/files');
        const data = await response.json();
        fileList.innerHTML = '';
        data.files.forEach(file => {
            const item = document.createElement('div');
            item.className = 'file-item';
            item.innerHTML = `<span>📄</span> ${file}`;
            item.onclick = () => previewFile(file);
            fileList.appendChild(item);
        });
    } catch (err) {
        console.error("Failed to fetch files", err);
    }
}

async function previewFile(filename) {
    try {
        const response = await fetch(`/files/${filename}`);
        const data = await response.json();
        fileContent.textContent = data.content;
        filePreview.classList.remove('hidden');
    } catch (err) {
        console.error("Failed to read file", err);
    }
}

closePreview.onclick = () => filePreview.classList.add('hidden');

// Initialization
setInterval(fetchLogs, 3000);
setInterval(fetchFiles, 5000);
fetchLogs();
fetchFiles();
