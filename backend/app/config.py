from decouple import config

MODEL_WEIGHTS_PATH = config("MODEL_WEIGHTS_PATH", default="weights/cassava_model.pt")
IMG_SIZE = config("IMG_SIZE", default=224, cast=int)

GEMINI_API_KEY = config("GEMINI_API_KEY", default="")
GEMINI_MODEL = config("GEMINI_MODEL", default="gemini-flash-latest")

CORS_ORIGIN = config(
    "CORS_ORIGIN",
    default="http://localhost:5173,http://127.0.0.1:5173",
)
CORS_ORIGINS = [origin.strip() for origin in CORS_ORIGIN.split(",") if origin.strip()]

# This order must match the class-index order used when training the model.
CLASS_NAMES = ["CBB", "CBSD", "CGM", "Healthy", "CMD"]
