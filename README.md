# AI Application Error-Fixing Agent

This project follows the implementation plan one stage at a time. **Stage 1 is
implemented:** send an error message to an LLM through OpenRouter and display a
plain-language answer. You can use either the graphical Streamlit interface or
the command-line interface. It does not inspect files, change code, or run tests.

## What is in this project?

- `error_fixer/cli.py` accepts an error message from the command line or prompts
  for one.
- `streamlit_app.py` provides a home page with project details and a separate
  error solver page.
- `error_fixer/llm.py` sends the message to OpenRouter using LangChain and
  returns the explanation.
- `.env.example` shows which settings you need. Your real `.env` file is kept
  out of Git.
- `requirements.txt` lists the Python packages used in Stage 1.

## Step-by-step: run the graphical interface on Windows

### 1. Install Python

Install a recent Python 3 version if it is not already installed. In PowerShell,
check that Python is available:

```powershell
py --version
```

### 2. Open the project folder

In PowerShell, change to the folder where you created or extracted this project:

```powershell
cd path\to\ai-error-fixing-agent
```

### 3. Create and activate a virtual environment

The virtual environment keeps this project's packages separate from other
Python projects:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use this for the current terminal only, then
activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 4. Install the project dependencies

```powershell
python -m pip install -r requirements.txt
```

`langchain-openai` provides the LangChain chat-model integration, and
`python-dotenv` loads local settings from `.env`. `streamlit` runs the graphical
interface in your browser.

### 5. Add your OpenRouter settings

Make a private environment file from the example:

```powershell
Copy-Item .env.example .env
```

Open `.env` and replace `your_openrouter_api_key_here` with your OpenRouter API
key. Keep this key private; do not paste it into source files or commit `.env`.
The default model can be changed by editing `OPENROUTER_MODEL` in `.env` to a
model available to your OpenRouter account.

### 6. Start the app

```powershell
streamlit run streamlit_app.py
```

Streamlit opens the home page in your browser. Review the project details, then
choose **Error Solver** in the navigation to paste an error or traceback and
select **Get answer**.

## Optional: use the command line

### 1. Submit an error

Pass an error in quotes:

```powershell
python -m error_fixer "ModuleNotFoundError: No module named 'sklearn'"
```

Or run without an argument and paste a one-line error when prompted:

```powershell
python -m error_fixer
```

You should receive a short explanation and a possible next step. The example
error commonly indicates that scikit-learn is missing from the active Python
environment; the agent only explains this and does not install it.

## How the program works

1. `streamlit run streamlit_app.py` starts the graphical interface. You can
   also use `python -m error_fixer` to start the CLI.
2. The interface or `cli.py` gets the error text from you.
3. `llm.py` loads `.env`, checks for the API key, and creates a LangChain
   `ChatOpenAI` client pointed at OpenRouter's API.
4. The error is sent as a user message with a brief instruction to explain it.
5. The answer is displayed in the browser or printed in the terminal when using
   the CLI.

## Troubleshooting

- **API key missing:** confirm `.env` is in the project root and contains a
  valid `OPENROUTER_API_KEY`.
- **Authentication or access error:** check that the key is valid and the
  selected model is available to your OpenRouter account.
- **Connection error:** check your internet connection and retry.
- **`No module named error_fixer`:** activate the virtual environment if needed
  and run the command from the project root (the folder containing
  `error_fixer/`).

## Next stages

After Stage 1 works, the plan can progress to Stage 2 (better analysis prompts),
then parsing, tools, and the agent loop. File inspection, approval-gated fixes,
FastAPI, memory, RAG, and Docker are intentionally not included yet.
