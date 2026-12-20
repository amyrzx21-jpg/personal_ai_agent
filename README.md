# Personal AI Agent

A modular personal AI assistant built with Python, SQLite, and Large Language Models (LLMs).

## Overview

Personal AI Agent is an ongoing project focused on building a personalized AI assistant that can maintain conversation history, extract user information, and use stored context to provide more relevant responses.

The project is designed with a modular architecture, making it easier to extend with new capabilities over time.

## Current Features

- **LLM Integration:** Connects to an LLM through an OpenAI-compatible API.
- **Conversation Memory:** Stores and retrieves recent conversations using SQLite.
- **Context Retrieval:** Searches previous messages using keyword-based matching.
- **User Profile Management:** Extracts and stores user preferences, goals, skills, and projects.
- **Profile Normalization:** Uses standardized keys to reduce duplicate profile entries.
- **Profile History:** Records changes to previously stored profile information.
- **Modular Architecture:** Separates core logic, memory, profile management, and LLM services.

## Project Structure

```text
personal-agent/
│
├── app/
│   ├── __init__.py
│   ├── cli.py
│   ├── core.py
│   │
│   └── services/
│       ├── __init__.py
│       ├── llm_service.py
│       ├── memory_manager.py
│       ├── profile_extractor.py
│       ├── profile_history.py
│       └── user_profile.py
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Tech Stack

- Python
- SQLite
- OpenAI-compatible API
- Groq API
- python-dotenv
- Git & GitHub

## Installation

1. Clone the repository:

```bash
git clone https://github.com/amyrzx21-jpg/personal_ai_agent.git
```

2. Navigate to the project directory:

```bash
cd personal_ai_agent
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_api_key
OPENAI_BASE_URL=your_api_base_url
OPENAI_MODEL=openai/gpt-oss-20b
```

5. Run the application:

```bash
python main.py
```

## Project Status

**Currently in development.**

The project already includes conversation memory, automatic profile extraction, profile management, and profile change history.

Future development will focus on:

- More advanced memory retrieval.
- Better context management.
- Improved agent reasoning and task handling.
- A graphical user interface.
- Additional personal productivity and automation capabilities.

## Author

Developed as a personal AI & Automation project.

