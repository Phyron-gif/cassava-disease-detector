# CassavaCare frontend

React + Vite interface for the Cassava Disease Detector. It provides a dashboard, image-upload flow, prediction results, browser-local prediction history, crop guide, and project information.

## Features

- Cassava leaf image upload and preview.
- Prediction class, confidence, and class probability display.
- Loading, empty, and error states.
- Prediction history stored locally in the browser (up to 30 entries).
- Responsive dashboard-style interface.

## Run locally

```bash
npm install
npm run dev
```

The development server runs at `http://localhost:5173`.

Start the FastAPI backend separately. The frontend defaults to:

```text
http://127.0.0.1:8000/api/
```

To use a different backend URL, create a `.env.local` file in this directory:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000/api/
```

Restart the Vite development server after changing environment variables.

## Prediction history

History is stored in the current browser using `localStorage`, through `src/utils/history.js`. It is not linked to a user account and does not sync across browsers or devices.

## Important notes

- The frontend displays model outputs; it does not independently verify disease diagnoses.
- The crop guide is general educational information, not professional treatment advice.
- The explainability area is a UI placeholder until a Grad-CAM result is provided by the backend.
