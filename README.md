# Cassava Disease Detector

A computer-vision project that classifies cassava leaf images into five categories. The repository contains a PyTorch CNN training pipeline, a FastAPI inference service, and a React + Vite interface. The backend can also request a farmer-facing explanation from Google's Gemini API.

> **Project status:** The source code, frontend history utility, training documentation, and model weights are present in this repository. The inference pipeline still needs its training-time normalization statistics restored and verified before predictions should be treated as reliable. This is a research/prototype project, not a replacement for diagnosis by an agricultural specialist.

## Supported classes

| Model label | Meaning |
| --- | --- |
| `CBB` | Cassava Bacterial Blight |
| `CBSD` | Cassava Brown Streak Disease |
| `CGM` | Cassava Green Mottle |
| `Healthy` | Healthy leaf |
| `CMD` | Cassava Mosaic Disease |

The label order is significant: it must match the class order used when the model was trained.

## Project components

- **Model:** Custom convolutional neural network implemented in PyTorch.
- **Training and evaluation:** `train.py`, `model.py`, and `evaluate.py`.
- **API:** FastAPI endpoint for image analysis and model inference.
- **Frontend:** React + Vite image-upload interface.
- **Recommendation support:** Gemini API integration for generating plain-language guidance from a model prediction.
- **Prediction history:** Recent predictions are stored in the user's browser (up to 30 entries); history is not synced across devices or accounts.

## Repository layout

```text
.
├── backend/                  FastAPI service and model weights
├── frontend/                 React + Vite application
├── model.py                  CNN architecture used for training
├── train.py                  Dataset splitting, augmentation, and training
├── evaluate.py               Evaluation and metrics
├── requirements.txt          Python dependencies
└── README.md
```

## Model and training

The network uses five convolutional blocks with channel sizes `3 → 16 → 32 → 64 → 128 → 256`, followed by a dropout layer and a fully connected classifier. Input images are resized to `224 × 224`.

The training script expects an ImageFolder dataset with these directories:

```text
cassava_dataset/
├── bacterial_blight/
├── brown_streak_disease/
├── green_mottle/
├── healthy/
└── mosaic_disease/
```

Training uses an 80/10/10 train-validation-test split with random seed `42`, class-aware augmentation for the two minority classes, class-weighted cross-entropy loss, Adam, and a `ReduceLROnPlateau` scheduler. The best checkpoint is selected using validation accuracy.

Example training command:

```bash
pip install -r requirements.txt

python train.py \
  --data-dir /path/to/cassava_dataset \
  --epochs 15 \
  --lr 1e-3 \
  --checkpoint-dir /path/to/checkpoints
```

The training script calculates RGB channel mean and standard deviation from the training split and writes them to `normalization_stats.json` in the checkpoint directory. The dataset and this generated statistics file are not currently included in the repository.

### Important inference integration note

The training and evaluation pipelines apply the calculated normalization values. The current backend preprocessing in `backend/app/model_service.py` resizes the image and converts it to a tensor, but does not yet apply those same values. The statistics file is also absent from the committed model artifacts. Therefore, the backend inference path is not yet confirmed to reproduce the training-time preprocessing. Restore the matching `normalization_stats.json` and update backend preprocessing before relying on prediction quality. Do not substitute guessed mean/std values.

The committed weights are located at `backend/weights/cassava_model.pt`. They are loaded as a state dictionary using the backend architecture definition.

## Running the backend

```bash
cd backend
python -m venv .venv

# macOS/Linux
source .venv/bin/activate

# Windows PowerShell
.venv\\Scripts\\Activate.ps1

pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8000
```

Configure the following values in `.env`:

| Variable | Purpose |
| --- | --- |
| `MODEL_WEIGHTS_PATH` | Model weights path; defaults to `weights/cassava_model.pt` |
| `IMG_SIZE` | Model input size; defaults to `224` |
| `GEMINI_API_KEY` | Gemini API key |
| `GEMINI_MODEL` | Gemini model name |

The API health endpoint is `http://127.0.0.1:8000/api/health`.

## Running the frontend

```bash
cd frontend
npm install
npm run dev
```

Vite serves the frontend at `http://localhost:5173` by default. The backend must also be running for image analysis.

## Request flow

1. A user selects a cassava leaf image in the React interface.
2. The frontend sends the image to the FastAPI analysis endpoint.
3. The backend preprocesses the image and runs the model.
4. The predicted class and confidence can be passed to Gemini to generate farmer-facing guidance.
5. The API returns the model result and recommendation response to the frontend.

If Gemini is unavailable, the application is designed to keep the model result separate from the recommendation error.

## Current limitations

- Training-time normalization statistics are not committed, and backend preprocessing has not yet been aligned with training/evaluation preprocessing.
- No confidence threshold or explicit inconclusive state is implemented; low-confidence outputs can still show a top class.
- Browser prediction history is local to one browser and device.
- The project has not been independently validated as an agricultural diagnostic tool. Users should seek confirmation from an agricultural extension officer, especially for uncertain results.
- Dataset files are not included in this repository.

## Team

- Sebenemaryam Ashebir Asnake
- Jedidiah Klenam Dogbey
- Tracy-Phyron Jinor

## License

No license has been specified.