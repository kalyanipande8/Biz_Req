# GenAI-Based Business Requirements Automation Platform

## Overview
This project is a GenAI application leveraging Custom GPT for automated business requirements gathering. It is designed to streamline the process of collecting requirements from stakeholders, specifically tailored for pharmaceutical workflows and patient safety domains.

## Features
- **Automated Requirements Gathering**: Interactive chat interface to interview stakeholders.
- **Custom GPT Integration**: specialized system prompts for Business Analysis in Pharma.
- **Requirements Analysis**: Automatically extracts and structures requirements from conversations.
- **Data Persistence**: Saves gathered requirements for documentation and review.

## Tech Stack
- **Frontend**: Streamlit
- **Backend**: Python
- **AI Engine**: OpenAI GPT-4 (via API)
- **Data Storage**: JSON (Prototype)

## Setup

1. **Clone the repository** (if applicable) or navigate to the project directory.

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Environment**:
   - Copy `.env.example` to `.env`.
   - Add your OpenAI API Key to `.env`.

5. **Run the Application**:
   ```bash
   streamlit run app.py
   ```

## Usage
1. Launch the app.
2. Enter your OpenAI API Key (if not in `.env`).
3. Interact with the AI Business Analyst to describe your workflows or needs.
4. Click "Analyze Gathered Requirements" to generate a structured report.
