# AI Video Assistant
### Intelligent Video Understanding Using Retrieval-Augmented Generation (RAG)

An AI-powered application that transforms video and audio content into structured, searchable knowledge. It enables users to extract transcripts, generate summaries, identify key information, and interact with video content through natural-language questions.

The project combines speech recognition, Large Language Models (LLMs), and Retrieval-Augmented Generation (RAG) to make video understanding more efficient and interactive.

---

## Overview

Understanding lengthy videos, lectures, and meeting recordings can be time-consuming. Finding specific information often requires reviewing the entire recording.

AI Video Assistant addresses this problem by converting video and audio content into searchable text and providing an intelligent question-answering interface.

Users can provide a YouTube URL or upload a local media file. The application processes the content and generates structured insights that users can explore through an interactive interface.

## Key Features

- Multiple Input Sources: Process YouTube videos or upload local audio and video files.
- Speech-to-Text Transcription: Convert spoken content into text.
- Multilingual Processing: Supports English and Hinglish language selection.
- AI-Powered Summarization: Generate concise summaries from lengthy recordings.
- Automatic Title Generation: Generate a descriptive title based on the content.
- Action Item Extraction: Identify important tasks and follow-up actions.
- Key Decision Identification: Extract significant decisions from conversations.
- Open Question Detection: Identify unresolved questions and discussion points.
- RAG-Based Question Answering: Ask contextual questions and retrieve relevant information from the processed content.
- Interactive Interface: Explore generated notes and interact with the content through a Streamlit application.

## System Architecture

```text
YouTube URL / Local Media Upload
              |
              v
       Audio Processing
              |
              v
       Speech Recognition
              |
              v
           Transcript
              |
       +------+------+
       |      |      |
       v      v      v
    Summary Action Decisions
            Items
              |
              v
        Text Processing
              |
              v
          Embeddings
              |
              v
          Vector Store
              |
              v
      Semantic Retrieval
              |
              v
           LLM + RAG
              |
              v
     Contextual Question
          Answering
              |
              v
      Streamlit Interface
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive user interface |
| RAG | Context-aware question answering |
| Large Language Models | Summarization and information extraction |
| Speech Recognition | Audio-to-text transcription |
| LangChain | RAG pipeline orchestration |
| Vector Database | Semantic storage and retrieval |
| FFmpeg / Audio Processing | Media preparation and processing |

Refer to requirements.txt and the implementation files for the exact libraries and model providers configured in the project.

## Project Structure

```text
AI-video-assistant/
│
├── app.py
├── main.py
├── requirements.txt
├── test.py
│
├── core/
│
├── public/
│
├── tests/
│
├── utlis/
│
└── README.md
```

## Getting Started

### Prerequisites

- Python installed on your system.
- Git installed.
- FFmpeg installed and accessible through your system PATH.
- Required API credentials for the configured AI services.

### 1. Clone the Repository

```bash
git clone https://github.com/ananya5453/AI-video-assistant.git
```

### 2. Navigate to the Project Directory

```bash
cd AI-video-assistant
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment:

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a .env file in the project root and add the API credentials required by your configuration.

```env
GROQ_API_KEY=your_groq_api_key
SARVAM_API_KEY=your_sarvam_api_key
```

Add only the variables required by your implementation. Never upload API keys or your .env file to GitHub.

### 6. Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to access the application.

## How to Use

1. Launch the application.
2. Select the preferred input method: YouTube URL or local audio/video upload.
3. Select the spoken language.
4. Start processing the recording.
5. Explore the generated title, transcript, summary, action items, decisions, and open questions.
6. Ask natural-language questions about the processed content using the RAG-powered interface.

## Example Use Cases

- Summarizing lengthy educational lectures.
- Extracting important information from technical presentations.
- Generating structured notes from meeting recordings.
- Identifying action items and decisions from discussions.
- Searching for specific information within long videos.
- Understanding video content without repeatedly watching the entire recording.

## Future Enhancements

- Timestamp-linked transcript navigation.
- Speaker identification and diarization.
- Exportable PDF meeting reports.
- Support for additional languages.
- Persistent conversation history.
- Enhanced retrieval and response evaluation.

## Security

- Store API credentials in environment variables.
- Never commit .env files or API keys.
- Exclude virtual environments, temporary media, and generated database files from version control.
- Use .gitignore to protect sensitive and unnecessary files.

## Author

Ananya S

Artificial Intelligence and Machine Learning Engineering

GitHub: https://github.com/ananya5453

---

Built as a hands-on exploration of Generative AI, speech processing, semantic retrieval, and Retrieval-Augmented Generation.
