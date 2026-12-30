import io

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image

from . import config, model_service, gemini_service

app = FastAPI(title="Cassava Leaf Disease Detector")

app.add_middleware(
    CORSMiddleware,
    allow_origins=config.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup():
    model_service.load_model()


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.post("/api/analyze")
async def analyze(file: UploadFile = File(...)):
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Please upload an image file.")

    try:
        contents = await file.read()
        image = Image.open(io.BytesIO(contents)).convert("RGB")
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Couldn't read that image — try a different file.",
        )

    try:
        prediction = model_service.predict(image)
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Model prediction failed. Check the backend logs.",
        )

    try:
        recommendation = gemini_service.get_recommendation(
            prediction["predicted_class"], prediction["confidence"]
        )
    except Exception as error:
        # Keep a successful model prediction even if the optional Gemini
        # recommendation service is unavailable.
        recommendation = None
        prediction["recommendation_error"] = str(error)

    return {**prediction, "recommendation": recommendation}
