# Complaint Intelligence Startup Guide

This guide explains how to install dependencies and run Complaint Intelligence locally. The application uses a React dashboard connected to the FastAPI backend.

## Prerequisites

- Windows 10/11 with PowerShell (commands for Linux/macOS are included where they differ)
- Python 3.11 or newer
- Node.js and npm for the React dashboard
- The project repository downloaded to your computer

Check that Python and Node.js are available:

```powershell
python --version
node --version
npm --version
```

## First-Time Setup

Open PowerShell and move to the project root. Replace the path below if the repository is in another location:

```powershell
cd "C:\Users\HARSHAL BARHATE\OneDrive\Desktop\NLP_Complaint_Analyzer"
```

Create and activate the Python environment, then install the backend dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell prevents environment activation, allow scripts only for the current terminal session and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
```

Install the frontend dependencies once:

```powershell
cd frontend
npm install
cd ..
```

The frontend uses `http://localhost:8000` for its API by default. To use another API address, create `frontend/.env` based on `frontend/.env.example` and set `VITE_API_URL` before starting Vite.

## Recommended: React Dashboard + FastAPI

Run the backend and frontend in separate PowerShell terminals. Keep both terminals open while using the app.

### 1. Start the API

In the first terminal, from the project root:

```powershell
cd "C:\Users\HARSHAL BARHATE\OneDrive\Desktop\NLP_Complaint_Analyzer"
.\.venv\Scripts\Activate.ps1
python -m uvicorn api.main:app --host 127.0.0.1 --port 8000 --reload
```

Wait until Uvicorn reports that the application has started. Check API health in a browser at:

```text
http://127.0.0.1:8000/api/health
```

The interactive API documentation is available at:

```text
http://127.0.0.1:8000/docs
```

### 2. Start the frontend

In a second terminal:

```powershell
cd "C:\Users\HARSHAL BARHATE\OneDrive\Desktop\NLP_Complaint_Analyzer\frontend"
npm run dev
```

Open the local URL printed by Vite, normally:

```text
http://localhost:5173
```

To stop either process, focus its terminal and press `Ctrl+C`.

### Linux / macOS commands

Activate the Python environment from the project root with:

```bash
source .venv/bin/activate
```

The API command is:

```bash
python -m uvicorn api.main:app --host 127.0.0.1 --port 8000 --reload
```

Start the frontend from the `frontend` directory:

```bash
npm install
npm run dev
```

## Model and Dataset Files

The application expects the category model and vectorizer in `models/` to provide trained category predictions. The sentiment model is also loaded from saved artifacts when available. If artifacts are absent, the API health response indicates which models are ready; sentiment has a fallback, while category predictions require the category artifacts.

For training workflows, see the commands and dataset requirements in [README.md](README.md) and [MASTER_PROJECT_GUIDE.md](docs/MASTER_PROJECT_GUIDE.md). Do not retrain simply to start the app when valid saved artifacts are already available.

The dashboard reads the local complaint dataset at `data/complaints.csv`. Without it, analytics may be empty, but the app can still start. Created complaint cases are stored in `data/cases.jsonl`, and status history is appended to the same case record.

## Quick Verification

1. Open `http://127.0.0.1:8000/api/health` and confirm the response has `"status":"ok"`.
2. Open `http://localhost:5173` and confirm the dashboard loads.
3. Submit a complaint longer than five characters in the analyzer and confirm a result is returned.

You can also check the API directly in PowerShell:

```powershell
$body = @{ text = "My credit report contains incorrect information and the issue was not fixed." } | ConvertTo-Json
Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/analyze" -Method Post -ContentType "application/json" -Body $body
```

## Troubleshooting

### `python` is not recognized

Install Python and enable the option to add it to `PATH`, then reopen PowerShell. On some systems, use `py` instead of `python` when creating the environment.

### `npm` is not recognized

Install Node.js (which includes npm), reopen PowerShell, and confirm `node --version` and `npm --version` work.

### PowerShell says scripts are disabled

Run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned` in that terminal, then activate `.venv` again. This setting applies only to the current PowerShell process.

### Port 8000 is already in use

Stop the existing API process with `Ctrl+C` in its terminal. If that terminal is unavailable, start this API on another port, for example `--port 8001`, and set `VITE_API_URL=http://localhost:8001` in `frontend/.env`. Restart Vite after changing the environment file.

### The frontend loads but cannot reach the API

Confirm the API is running, verify `/api/health`, and ensure the frontend's `VITE_API_URL` points to the API host and port. Restart the Vite server after changing `.env` values.

### Predictions are unavailable

Check the `model_ready` value from `/api/health`. If it is `false`, train the category model using the dataset and instructions described in the project README and master guide.

### NLTK data is missing

Download the required resources from the activated environment:

```powershell
python -c "import nltk; nltk.download('stopwords'); nltk.download('wordnet'); nltk.download('omw-1.4')"
```

## Related Documentation

- [README.md](README.md): project overview, features, and workflows
- [MASTER_PROJECT_GUIDE.md](docs/MASTER_PROJECT_GUIDE.md): current architecture and technical reference
- [DEPLOYMENT.md](docs/DEPLOYMENT.md): deployment configuration and hosting notes