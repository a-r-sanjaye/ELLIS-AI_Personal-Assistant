document.addEventListener('DOMContentLoaded', () => {

    const chatMessages = document.getElementById('chat-messages');
    const chatScroller = document.querySelector('.chat-scroller');
    const welcomeScreen = document.getElementById('welcome-screen');
    const userInput = document.getElementById('user-input');
    const sendBtn = document.getElementById('send-btn');
    const typingIndicator = document.getElementById('typing-indicator');
    const uploadBtn = document.getElementById('upload-btn');
    const fileInput = document.getElementById('file-input');
    const filePreviews = document.getElementById('file-previews');
    const micBtn = document.getElementById('mic-btn');
    const newChatBtn = document.getElementById('new-chat');
    const searchChatBtn = document.getElementById('search-chat');
    const historyList = document.getElementById('history-list');

    let uploadedFiles = [];

    /* ======================
       AI VOICE READING
    ====================== */

    function speakText(text) {
        window.speechSynthesis.cancel();
        const speech = new SpeechSynthesisUtterance(text);
        speech.lang = "en-US";
        speech.rate = 1;
        speech.pitch = 1;
        window.speechSynthesis.speak(speech);
    }

    /* ======================
       WEB SPEECH API
    ====================== */

    let recognition;
    if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
        const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
        recognition = new SpeechRecognition();
        recognition.continuous = false;
        recognition.interimResults = false;
        recognition.lang = 'en-US';

        recognition.onstart = () => {
            micBtn.classList.add('listening');
            micBtn.style.background = '#ff0000'; // Feedback: Red when listening
            userInput.placeholder = "Listening...";
        };

        recognition.onresult = (event) => {
            const transcript = event.results[0][0].transcript;
            userInput.value = transcript;
            handleSendMessage();
        };

        recognition.onerror = (event) => {
            console.error('Speech recognition error:', event.error);
            stopListening();
        };

        recognition.onend = () => {
            stopListening();
        };
    }

    function startListening() {
        if (recognition) {
            try {
                recognition.start();
            } catch (e) {
                console.error("Recognition already started or error:", e);
            }
        } else {
            alert("Speech recognition is not supported in this browser.");
        }
    }

    function stopListening() {
        micBtn.classList.remove('listening');
        micBtn.style.background = 'var(--accent-primary)';
        userInput.placeholder = "Message Ellis AI...";
    }

    /* ======================
       FETCH CHAT HISTORY
    ====================== */

    async function fetchHistory() {

        try {

            const response = await fetch('/history?limit=10');
            const history = await response.json();

            renderHistory(history);

        } catch (error) {

            console.error('Error fetching history:', error);

        }

    }

    function renderHistory(history) {

        historyList.innerHTML = '';

        if (history.length === 0) {

            historyList.innerHTML =
                '<div class="history-item"><span>No recent chats</span></div>';

            return;

        }

        history.forEach((conv) => {

            const item = document.createElement('div');

            item.className = 'history-item';

            const title = conv.user.length > 25
                ? conv.user.substring(0, 22) + '...'
                : conv.user;

            item.innerHTML = `
                <span>${title}</span>
                <i data-lucide="message-square" size="14"></i>
            `;

            item.addEventListener('click', () => loadConversation(conv));

            historyList.appendChild(item);

        });

        lucide.createIcons();

    }

    function loadConversation(conv) {

        if (welcomeScreen) {

            welcomeScreen.style.display = 'none';
            chatScroller.classList.add('has-messages');

        }

        chatMessages.innerHTML = '';

        appendMessage('user', conv.user);
        appendMessage('ai', conv.ai);

    }

    /* ======================
       MARKDOWN PARSER
    ====================== */

    function parseMarkdown(text) {

        let html = text.replace(/```([\s\S]*?)```/g, (match, code) => {

            return `
                <div class="code-container">
                    <pre><code>${code.trim()}</code></pre>
                    <button class="copy-btn" onclick="copyToClipboard(this)">COPY</button>
                </div>
            `;

        });

        html = html.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
        html = html.replace(/\n/g, '<br>');

        return html;

    }

    window.copyToClipboard = (btn) => {

        const code = btn.previousElementSibling.innerText;

        navigator.clipboard.writeText(code).then(() => {

            const originalText = btn.innerText;

            btn.innerText = 'COPIED!';

            setTimeout(() => {

                btn.innerText = originalText;

            }, 2000);

        });

    };

    /* ======================
       APPEND MESSAGE
    ====================== */

    function appendMessage(role, text) {

        if (welcomeScreen) {

            welcomeScreen.style.display = 'none';
            chatScroller.classList.add('has-messages');

        }

        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${role}`;

        const avatar = document.createElement('div');
        avatar.className = 'avatar';
        avatar.innerText = role === 'ai' ? 'E' : 'U';

        const bubble = document.createElement('div');
        bubble.className = 'bubble';

        bubble.innerHTML = parseMarkdown(text);

        if (role === 'ai') {

            const voiceBtn = document.createElement('button');

            voiceBtn.innerText = "🔊";

            voiceBtn.style.cssText = `
                margin-top:6px;
                border:3px solid black;
                background:var(--accent-primary);
                font-weight:bold;
                cursor:pointer;
                padding:4px 8px;
            `;

            voiceBtn.addEventListener("click", () => speakText(text));

            bubble.appendChild(voiceBtn);

            messageDiv.appendChild(avatar);
            messageDiv.appendChild(bubble);

        } else {

            messageDiv.appendChild(bubble);
            messageDiv.appendChild(avatar);

        }

        chatMessages.appendChild(messageDiv);

        scrollToBottom();

    }

    function scrollToBottom() {

        chatScroller.scrollTop = chatScroller.scrollHeight;

    }

    /* ======================
       SEND MESSAGE
    ====================== */

    async function handleSendMessage() {

        const message = userInput.value.trim();

        if (!message && uploadedFiles.length === 0) return;

        appendMessage('user', message);

        const userText = message;

        userInput.value = '';
        userInput.style.height = 'auto';

        clearPreviews();

        typingIndicator.style.display = 'block';
        scrollToBottom();

        try {

            const response = await fetch('/chat', {

                method: 'POST',

                headers: { 'Content-Type': 'application/json' },

                body: JSON.stringify({ text: userText })

            });

            const data = await response.json();

            typingIndicator.style.display = 'none';

            if (data.ellis) {

                typeResponse(data.ellis);

                fetchHistory();

            } else {

                typeResponse("I'm sorry, I couldn't process that.");

            }

        } catch (error) {

            console.error('Error:', error);

            typingIndicator.style.display = 'none';

            typeResponse("Error connecting to my brain.");

        }

    }

    /* ======================
       TYPING EFFECT
    ====================== */

    function typeResponse(text) {

        const messageDiv = document.createElement('div');
        messageDiv.className = 'message ai';

        const avatar = document.createElement('div');
        avatar.className = 'avatar';
        avatar.innerText = 'E';

        const bubble = document.createElement('div');
        bubble.className = 'bubble';

        bubble.style.whiteSpace = 'pre-wrap';

        messageDiv.appendChild(avatar);
        messageDiv.appendChild(bubble);

        chatMessages.appendChild(messageDiv);

        let i = 0;
        const speed = 15;

        function type() {

            if (i < text.length) {

                bubble.appendChild(document.createTextNode(text.charAt(i)));

                if (i === text.length - 1) {

                    bubble.style.whiteSpace = 'normal';
                    bubble.innerHTML = parseMarkdown(text);

                    const voiceBtn = document.createElement('button');

                    voiceBtn.innerText = "🔊";

                    voiceBtn.style.cssText = `
                        margin-top:6px;
                        border:3px solid black;
                        background:var(--accent-primary);
                        font-weight:bold;
                        cursor:pointer;
                        padding:4px 8px;
                    `;

                    voiceBtn.addEventListener("click", () => speakText(text));

                    bubble.appendChild(voiceBtn);

                    lucide.createIcons();
                }

                i++;

                scrollToBottom();

                setTimeout(type, speed);

            }

        }

        type();

    }

    /* ======================
       INPUT EVENTS
    ====================== */

    userInput.addEventListener('keydown', (e) => {

        if (e.key === 'Enter' && !e.shiftKey) {

            e.preventDefault();
            handleSendMessage();

        }

    });

    userInput.addEventListener('input', function () {

        this.style.height = 'auto';
        this.style.height = (this.scrollHeight) + 'px';

    });

    sendBtn.addEventListener('click', handleSendMessage);

    /* ======================
       FILE UPLOAD
    ====================== */

    uploadBtn.addEventListener('click', () => fileInput.click());

    micBtn.addEventListener('click', () => {
        if (micBtn.classList.contains('listening')) {
            recognition.stop();
        } else {
            startListening();
        }
    });

    fileInput.addEventListener('change', (e) => handleFiles(e.target.files));

    function handleFiles(files) {

        Array.from(files).forEach(file => {

            uploadedFiles.push(file);

            const preview = document.createElement('div');

            preview.style.cssText =
                "background: var(--accent-secondary); border: 2px solid black; padding: 5px; font-size: 0.8rem; font-weight: bold;";

            preview.innerHTML = `${file.name}`;

            filePreviews.appendChild(preview);

        });

    }

    function clearPreviews() {

        uploadedFiles = [];
        filePreviews.innerHTML = '';

    }

    /* ======================
       SIDEBAR ACTIONS
    ====================== */

    searchChatBtn.addEventListener('click', () => {

        userInput.focus();

        userInput.placeholder = "Search for a past chat...";

        setTimeout(() => {

            userInput.placeholder = "Message Ellis AI...";

        }, 3000);

    });

    newChatBtn.addEventListener('click', () => {

        chatMessages.innerHTML = `
            <div class="welcome-container" id="welcome-screen">
                <h1 class="welcome-title">Hi. How can <br>I help you?</h1>
            </div>
        `;

        chatScroller.classList.remove('has-messages');

    });

    /* ======================
       INITIAL LOAD
    ====================== */

    fetchHistory();

});