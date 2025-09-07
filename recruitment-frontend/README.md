# Recruitment Frontend (Angular, Standalone)

A minimal Angular frontend for your Recruitment System (FastAPI backend).

## Prereqs
- Node 18+
- Angular CLI: `npm i -g @angular/cli`

## Install
```bash
npm i
```

## Configure API URL
- Dev: edit `src/environments/environment.ts` (default `http://localhost:8000`)
- Prod: edit `src/environments/environment.prod.ts`

## Run
```bash
npm start
# http://localhost:4200
```

## Pages
- `/` — Dashboard (KPIs)
- `/candidates` — List
- `/candidates/new` — Register with resume upload (multipart)
- `/candidates/:id` — Candidate detail (scores, skills, achievements, run process + polling)
- `/candidates/:id/test` — Round 2 Technical Assessment (fetch questions, submit answers)

## Backend endpoints expected
- `POST /candidates` — Form(name,email), resume UploadFile
- `GET /candidates` — list
- `GET /candidates/:id` — details
- `POST /candidates/:id/run` — run all rounds (blocking server-side) + polling
- `GET /candidates/:id/questions` — MCQs
- `POST /candidates/:id/answers` — { answers: { [qid]: 'A'|'B'|'C'|'D' } } => score, status
- `POST /candidates/:id/hr` — run HR (optional)

## Notes
- This app uses standalone components (no AppModule).
- Styling is plain SCSS, easy to migrate to Material/Tailwind later.
- For real-time logs, consider adding SSE/WebSocket on the backend and an EventSource client here.
