# AI Proposal Generator Project: Instructions

This document provides a complete guide to understanding, setting up, and running the AI Proposal Generator. This project is designed to help freelancers automatically create personalized proposals for job postings.

## 🎯 Project Goal

The main objective of this project is to build a system of AI agents that work together to analyze a job description, map a user's skills to the job's requirements, and write a professional, confident, and concise proposal. This helps freelancers, especially those with little direct experience, to apply for jobs more effectively.

## 🛠️ Core Technologies & Libraries

This project relies on a few key Python libraries to function. Here’s what each one does:

### 1. **CrewAI (`crewai`)**
- **Purpose**: This is the core framework used to build and manage our team of AI agents.
- **How it's used**: CrewAI allows us to define agents with specific roles (e.g., `JobReaderAgent`), assign them tasks (e.g., `analyze_job_description`), and make them collaborate in a structured way (sequentially in our case). It orchestrates the entire workflow, passing information from one agent to the next.

### 2. **LangChain OpenAI (`langchain-openai`)**
- **Purpose**: This library acts as the bridge between our application and a powerful Large Language Model (LLM), such as OpenAI's GPT-4.
- **How it's used**: We use it to initialize the LLM that our agents will use to "think" and perform their tasks. It handles the API calls to OpenAI, sending our prompts and receiving the generated text.

### 3. **Python DotEnv (`python-dotenv`)**
- **Purpose**: This is a utility library for managing environment variables. It keeps sensitive information like API keys out of the main codebase.
- **How it's used**: We use it to load the `OPENAI_API_KEY` from a `.env` file. This is a security best practice that prevents you from accidentally sharing your secret key.

---

## 🚀 Setup and Installation Guide

Follow these steps to get the project running on your local machine.

### Prerequisites
- **Python**: Make sure you have Python 3.11 or newer installed.
- **OpenAI API Key**: You will need an API key from OpenAI to use their language models. You can get one from the [OpenAI Platform](https://platform.openai.com/api-keys).

### Step 1: Set Up a Virtual Environment
A virtual environment is a self-contained directory that holds a specific version of Python plus all the necessary libraries for a project. This is highly recommended to avoid conflicts between projects.

Open your terminal in the project directory and run:

```bash
# Replace 'python' with 'python3' or the full path if needed
python -m venv venv
```

### Step 2: Activate the Virtual Environment
Before you install any libraries, you need to "activate" the environment.

- **On Windows:**
  ```powershell
  .\venv\Scripts\Activate.ps1
  ```
  *(If you get an error, you may need to run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process` first and then try again.)*

- **On macOS and Linux:**
  ```bash
  source venv/bin/activate
  ```

Once activated, you will see `(venv)` at the beginning of your terminal prompt.

### Step 3: Install Required Libraries
Install all the project dependencies using the `requirements.txt` file.

```bash
pip install -r requirements.txt
```

### Step 4: Create the Environment File
This project needs your OpenAI API key to run.

1.  Create a new file named `.env` in the root of the project folder.
2.  Open the `.env` file and add your API key in the following format:
    ```
    OPENAI_API_KEY="your_secret_api_key_goes_here"
    ```
3.  Save the file. The `main.py` script is configured to automatically load this key.

---

## ▶️ How to Run the Project

With the setup complete, running the project is simple.

1.  Make sure your virtual environment is still active.
2.  Run the `main.py` script from your terminal:
    ```bash
    python main.py
    ```
3.  The script will start, and you will see the agents' progress printed to the console. At the end, the final, polished proposal will be displayed.

## 🎨 How to Customize

You can easily customize the input to generate proposals for different jobs.

1.  **Change the Job and Skills**: Open `main.py` and modify the `job_description` and `user_skills` variables with your own data.
2.  **Adjust the Agents**: You can change the agents' `role`, `goal`, and `backstory` in `agents.py` to fine-tune their behavior.
3.  **Modify the Tasks**: The instructions for each agent can be updated in `tasks.py`. You can change the `description` and `expected_output` for any task.
