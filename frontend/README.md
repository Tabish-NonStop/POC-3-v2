# Nextflow Monitor Frontend

Production-ready React + Vite + TypeScript frontend for a Nextflow monitoring platform.

## Features

- Landing page
- Dashboard with pipelines, all runs, and active runs
- Pipeline details page
- Run details page
- Polling every few seconds for near real-time updates
- Status badges
- Responsive white + green UI
- Minimal dependencies

## Run locally

```bash
cp .env.example .env
npm install
npm run dev
```

## Environment variables

```env
VITE_API_BASE_URL=http://localhost:8000
VITE_POLL_INTERVAL_MS=4000
```

The app expects your FastAPI backend routes under:

- `/api/v1/dashboard/pipelines`
- `/api/v1/dashboard/runs`
- `/api/v1/dashboard/runs/active`
- `/api/v1/dashboard/runs/{run_id}`
- `/api/v1/dashboard/runs/{run_id}/tasks`
- `/api/v1/dashboard/runs/{run_id}/process-stats`
- `/api/v1/dashboard/runs/{run_id}/events`
- `/api/v1/dashboard/runs/{run_id}/artifacts`

## Production build

```bash
npm run build
```

## Docker

```bash
docker build -t nextflow-monitor-frontend .
docker run -p 8080:80 nextflow-monitor-frontend
```
