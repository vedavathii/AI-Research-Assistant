#  AI Research Assistant

### A Multi-Agent AI Research System

An AI-powered research assistant that automates web research, information summarization, and structured report generation using three specialized AI agents.

##  Project Overview

The AI Research Assistant is a multi-agent application designed to simplify the research process.

Users can enter any research topic and receive relevant web search results, AI-generated summaries, and structured research reports through an interactive Gradio interface.

##  Features

-  **Web Research Agent:** Searches the internet and collects relevant information.
-  **Summarizer Agent:** Analyzes and summarizes collected research information.
-  **Report Generator Agent:** Generates structured research reports.
-  **Gradio Interface:** Provides a simple and interactive user interface.
-  **Source References:** Displays links to collected research sources.
-  **Automated Workflow:** Connects all three agents into one research pipeline.

##  System Architecture

The application follows a sequential multi-agent workflow:

User Input  
↓  
Research Agent  
↓  
Summarizer Agent  
↓  
Report Generator Agent  
↓  
Final Research Report

##  Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Gemini API | AI-powered text generation |
| DDGS | Web search |
| Gradio | User interface |
| Python-dotenv | Environment variable management |

##  Project Structure

```text
AI_Research_Assistant/
│
├── main.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

##  Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd AI-Research-Assistant
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Gemini API Key

Create a `.env` file in the project directory.

Add your API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Get your API key from Google AI Studio.

https://aistudio.google.com/

### 7. Run the application

```bash
python main.py
```

Open the local URL displayed in your terminal.

Usually:

http://127.0.0.1:7860

##  How to Use

1. Launch the application.
2. Enter a research topic.
3. Click the Generate Research Report button.
4. The Research Agent collects web information.
5. The Summarizer Agent generates a summary.
6. The Report Generator creates a structured report.
7. View the summary, final report, and research sources in the interface.

##  Example Research Topics

- Impact of Artificial Intelligence on Education
- Applications of Machine Learning in Healthcare
- Large Language Models
- Generative AI and Its Future
- Artificial Intelligence in Robotics

##  Future Enhancements

- PDF report downloads.
- Research paper integration.
- Advanced source credibility filtering.
- Multi-language research support.
- Improved agent collaboration.
- Research history and document storage.

##  Security

- API keys are stored in environment variables.
- The `.env` file should never be uploaded to GitHub.
- Never share your private API keys.

##  Author

**Vedavathi Bachu**

AI & Data Science Student

---

