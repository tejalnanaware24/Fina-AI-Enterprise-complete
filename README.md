# Fina-AI Enterprise (MVP) - Generated ZIP

This is a generated minimal MVP for the Fina-AI Enterprise project. It contains:

- backend/ : FastAPI backend with two example routers (excel upload, ai analyze)
- frontend/: Vite + React minimal app that calls the backend
- excel_examples/: Sample VBA macro to post selection to backend
- README and basic requirements/package files

## Quickstart (Backend)
1. cd backend
2. python -m venv venv
3. Activate the venv:
   - Windows (Git Bash): source venv/Scripts/activate
   - Mac/Linux: source venv/bin/activate
4. pip install -r requirements.txt
5. uvicorn main:app --reload
6. Open http://127.0.0.1:8000/docs

## Quickstart (Frontend)
1. cd frontend
2. npm install
3. npm run dev
4. Open http://localhost:5173

## Notes
- `services/openai_service.py` is a placeholder. Add your OpenAI key as an environment variable `OPENAI_API_KEY` and integrate the SDK.
- This generated repo is a minimal starter. Expand routers, add authentication, persistent storage, and tests for production.

## CI / GitHub Actions
A simple GitHub Actions workflow is included at `.github/workflows/ci.yml`. It:
- Installs backend Python dependencies and verifies import of FastAPI
- Installs frontend dependencies and builds the Vite app

You can extend this to run tests, linters, and security scans.

## Docker
Dockerfiles are included for both backend and frontend.

Build backend image:
```bash
docker build -t fina-ai-backend -f backend/Dockerfile .
docker run -p 8000:8000 -e OPENAI_API_KEY=$OPENAI_API_KEY fina-ai-backend
```

Build frontend image:
```bash
docker build -t fina-ai-frontend -f frontend/Dockerfile .
docker run -p 80:80 fina-ai-frontend
```

## Deploying Backend to Railway
1. Create a Railway project and connect your GitHub repo.
2. Set the Railway service to use the `/backend` folder as the root.
3. Configure the environment variable `OPENAI_API_KEY` in Railway.
4. Railway will build the Dockerfile or run your start command automatically.
5. Set the service port to `8000` (Railway typically handles this automatically).

## Deploying Frontend to Vercel
1. Connect your GitHub repo to Vercel.
2. In Vercel project settings, set the root to `/frontend`.
3. Build command: `npm run build`
4. Output directory: `dist`
5. Add an Environment Variable `VITE_API_BASE` (example: `https://<your-backend-url>`).
6. Deploy. Vercel will host the static frontend and serve it over HTTPS.

## Notes on OpenAI Integration
- The backend `services/openai_service.py` uses the `openai` package. Install it by uncommenting it in `backend/requirements.txt` and installing, or run:
  ```bash
  pip install openai
  ```
- Set `OPENAI_API_KEY` as an environment variable locally and in Railway.

## Environment variables and local .env
Copy `backend/.env.example` to `backend/.env` and add your `OPENAI_API_KEY`. The backend loads `.env` at startup using `python-dotenv`.

## Tests
A simple pytest test is included at `backend/tests/test_ai_analyze.py`. To run locally:
```bash
cd backend
python -m venv venv
source venv/Scripts/activate   # Windows Git Bash or PowerShell: venv\Scripts\activate
pip install -r requirements.txt
pytest -q
```
The GitHub Actions workflow runs these tests on push/pull requests.
