# Ellis AI - Your Personal Jarvis

Ellis is an Enhanced Logic & Lifelike Intelligent System designed to be your personal AI assistant. It combines powerful LLMs with direct system access to help you code, research, and automate your daily tasks.

## 🚀 Quick Start

1. **Install Dependencies**:
   ```bash
   pip install flask groq python-dotenv speechrecognition pyttsx3 pvporcupine pyaudio psutil beautifulsoup4 requests
   ```
2. **Setup Environment**:
   - Create a `.env` file with your `GROQ_API_KEY`, `PICOVOICE_ACCESS_KEY`, etc.
3. **Run the Web UI**:
   ```bash
   python app.py
   ```
4. **Access Ellis**:
   - Open http://127.0.0.1:5000 in your browser.

## 🧠 System Architecture

Ellis is built on a modular architecture that separates interaction, reasoning, and execution.

- **User Interaction**: Web Chat & Voice
- **AI Brain**: Llama 3 (via Groq)
- **Tool Suite**: System Control, Research, Coding, and more.

For a detailed breakdown, see [ARCHITECTURE.md](./ARCHITECTURE.md).

## 🚀 Key Features

### 🧠 Intelligence & Memory
- **AI Chatbot Engine**: Groq-powered brain with multi-tool orchestration.
- **Persistent Memory**: SQLite storage for conversations, notes, and tasks.
- **Autonomous AI Agent**: Handles multi-step requests autonomously.
- **Coding Assistant**: Expert help with programming and debugging.

### 🛠️ Execution & Automation
- **System Control**: Open applications, search files, and monitor hardware (CPU/RAM).
- **Internet Research**: Real-time web browsing and information retrieval.
- **Email Automation**: Send emails directly through voice or chat.
- **Calendar Reminders**: Manage upcoming events and persistent reminders.
- **Job Finder AI**: Specialized career search automation via LinkedIn.

### 👁️ Voice & Vision
- **Wake Word Activation**: Activate Jarvis with the wake word "Bumblebee".
- **Voice Assistant**: Multilingual speech recognition and text-to-speech.
- **Computer Vision**: Live screen capture and visual desktop analysis.

### 💻 Interface
- **Modern Web UI**: A sleek, centered Neobrutalist chat interface.
- **Interactive Sidebar**: Easy access to history and settings.

---
*Created by Sanjaye*
