# Ellis AI Platform Architecture

This document outlines the high-level architecture of the Ellis AI Platform.

## System Architecture

```mermaid
graph TD
    A[User Interaction Layer] --> B[Processing Layer]
    B --> C[AI Brain Layer]
    C --> D[Tool Execution Layer]
    C --> E[Memory Layer]
    D --> F[Output Layer]
    E --> C

    subgraph "User Interaction Layer"
        A1[Chat Input]
        A2[Voice Input]
    end

    subgraph "Processing Layer"
        B1[Wake Word Detection]
        B2[Speech Recognition]
        B3[Command Processing]
    end

    subgraph "AI Brain Layer"
        C1[Natural Language Understanding]
        C2[Conversation Engine]
        C3[Tool Decision Engine]
    end

    subgraph "Tool Execution Layer"
        D1[System Control]
        D2[Internet Research]
        D3[Coding Assistant]
        D4[Job Finder]
        D5[Task Manager]
        D6[Vision AI]
    end

    subgraph "Memory Layer"
        E1[Conversation History]
        E2[User Notes]
        E3[Long-Term Knowledge]
    end

    subgraph "Output Layer"
        F1[Text Response]
        F2[Voice Response]
    end
```

## Layers Detail

### 1. User Interaction Layer
- **Chat Input**: Web-based text interface for direct user queries.
- **Voice Input**: Microphone input for hands-free interaction.

### 2. Processing Layer
- **Wake Word Detection**: Listening for "Bumblebee" or "Hey Ellis" to activate.
- **Speech Recognition**: Converting voice input into text for the brain.
- **Command Processing**: Initial intent routing and system command handling.

### 3. AI Brain Layer
- **Natural Language Understanding (NLU)**: Parsing user intent and context.
- **Conversation Engine**: Managing the flow of dialogue using LLMs (Groq/Llama).
- **Tool Decision Engine**: Determining which system functions to call based on user needs.

### 4. Tool Execution Layer
- **System Control**: Managing hardware, local files, and applications.
- **Internet Research**: Real-time web searching and information gathering.
- **Coding Assistant**: specialized support for writing, debugging, and explaining code.
- **Job Finder**: Assisting with career searches and openings.
- **Task Manager**: help with planning and productivity.
- **Vision AI**: (Planned) Image analysis and visual understanding.

### 5. Memory Layer
- **Conversation History**: Short-term context of the current session.
- **User Notes**: Explicitly stored user information and data.
- **Long-Term Knowledge**: Persistent database of user preferences and past interactions.

### 6. Output Layer
- **Text Response**: Visual feedback in the chat UI.
- **Voice Response**: Text-to-speech output using `pyttsx3`.
