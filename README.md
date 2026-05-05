# Autonomous Research Agent

This project is a multi-agent system that generates structured research reports with citations and iterative improvements.

## Overview

The system takes a topic, breaks it down into subtopics, gathers information from the web, summarizes it into a report, and refines the output through multiple passes.

## Architecture

### Agents

* Planner Agent
  Splits the main topic into structured sections such as:

  * Core concepts
  * Applications
  * Challenges
  * Future trends

* Researcher Agent
  Performs web searches using DuckDuckGo and extracts content from web pages.

* Summarizer Agent
  Generates detailed content for each section using retrieved data and adds inline citations.

* Critic Agent
  Reviews the generated report, identifies gaps, and suggests improvements.

### Tools

* Web Search
  Implemented using DuckDuckGoSearchRun.

* Scraper
  Uses BeautifulSoup to extract clean text from web pages.

### Memory Layer

* Vector Store (RAG)
  Uses FAISS and OpenAI embeddings to store and retrieve document chunks for better context during generation.

### Orchestration

* Orchestrator
  Controls the full workflow:

  1. Planning
  2. Research
  3. Summarization
  4. Critique and refinement loops

## How to Run

### 1. Setup Environment

Create a .env file in the root directory and add your OpenAI API key:

OPENAI_API_KEY=your_api_key_here

### 2. Install Dependencies

pip install -r requirements.txt

### 3. Start Backend (FastAPI)

python api/main.py

Backend will run at:
http://localhost:8000

### 4. Start Frontend (Streamlit)

streamlit run frontend/app.py

Open the URL shown in the terminal (usually):
http://localhost:8501

## Project Structure

research-agent/
├── agents/
│   ├── planner.py
│   ├── researcher.py
│   ├── summarizer.py
│   ├── critic.py
├── memory/
│   └── vector_store.py
├── tools/
│   ├── search.py
│   ├── scraper.py
├── core/
│   └── orchestrator.py
├── api/
│   └── main.py
├── frontend/
│   └── app.py
└── requirements.txt

## Notes

* Designed for modular experimentation with multi-agent workflows.
* Can be extended with additional tools, agents, or data sources.
* Works best with a stable internet connection for web search and scraping.
