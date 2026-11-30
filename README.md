# Driver Risk AI

Driver Risk AI is a proof-of-concept dashboard that uploads driver videos, analyzes unsafe objects and driving actions, calculates a risk score, and ranks drivers.

## Stack

- **Backend:** Python, FastAPI
- **Machine learning:** YOLOv8, V-JEPA2
- **Frontend:** React 19, Create React App
- **Storage:** Local JSON and media files

## Project structure

```text
driver-risk-ai/
├── backend/
│   ├── app/
│   │   ├── api/          # Upload, analysis, and results endpoints
│   │   ├── ml/           # Detection and risk-scoring logic
│   │   └── storage/      # Uploaded videos, frames, results, and index
│   ├── main.py
│   └── requirements.txt
└── frontend/
    ├── public/
    └── src/
        └── components/
```

## Prerequisites

- Python 3.10 or newer
- Node.js 18 or newer
- npm

## Backend setup

Run commands from the project root.

```powershell
cd backend
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
uvicorn main:app --reload
```

The API runs at `http://127.0.0.1:8000`. Interactive API documentation is available at `http://127.0.0.1:8000/docs`.

## Frontend setup

Open a second terminal in the project root.

```powershell
cd frontend
npm install
npm start
```

The dashboard runs at `http://localhost:3000`.

## API

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/health` | Check backend availability |
| `POST` | `/upload-video` | Upload a video with multipart fields `driver_id` and `video` |
| `POST` | `/analyze-video/{video_id}` | Extract frames and calculate the driver's risk result |
| `GET` | `/results/{video_id}` | Retrieve a saved analysis result |
| `GET` | `/drivers/ranking` | Retrieve the ranked driver list |

## Normal workflow

1. Start the backend and frontend.
2. Enter a driver ID and select a video.
3. Upload and analyze the video.
4. View the risk result and driver ranking in the dashboard.

## Data and generated files

Runtime-generated videos, frames, result JSON files, Python environments, model caches, and downloaded model weights are excluded from Git. Keep test or sample media outside the repository if it contains private or identifiable information.