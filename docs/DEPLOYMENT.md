# Deployment

The project now supports two interfaces:

- Streamlit: `app.py`, useful for a simple academic demo
- React + FastAPI: premium frontend and API for public access

## Local React + FastAPI run

Open two terminals in the project root.

### Terminal 1: API

```powershell
.\.venv\Scripts\Activate.ps1
python -m uvicorn api.main:app --reload --port 8000
```

The API is available at `http://localhost:8000`. API documentation is at `http://localhost:8000/docs`.

### Terminal 2: frontend

```powershell
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`.

## Production build

```powershell
cd frontend
npm run build
```

The generated files are in `frontend/dist`.

## Public deployment with Render

The repository includes `render.yaml` for a two-service deployment:

1. Push the repository to GitHub.
2. Create a Render Blueprint and select the repository.
3. Render creates the Python API and static frontend.
4. Copy the API service URL, for example `https://complaint-intelligence-api.onrender.com`.
5. Set the frontend environment variable:

```text
VITE_API_URL=https://complaint-intelligence-api.onrender.com
```

6. Redeploy the frontend service.

The frontend is then publicly accessible from its Render URL. The API model files and dataset must be included in the deployment repository or downloaded during the API build. Do not commit secrets or private customer data.

## Alternative hosting

- API: Render, Railway, Fly.io, or a small VPS
- Frontend: Render Static Site, Netlify, or Vercel

The API must be deployed separately from the static frontend because the saved Python model runs on the server.

## Deployment cautions

- The current dataset is approximately 75 MB and may be unsuitable for some free hosting limits.
- Prefer committing only the trained model files and evaluation JSON, or use object storage for the dataset.
- Public deployment should add authentication, rate limiting, and privacy controls before handling real customer complaints.
- This project is currently an academic demonstration, not a production customer-support service.
