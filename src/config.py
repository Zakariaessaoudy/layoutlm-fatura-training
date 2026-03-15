from pathlib import Path

PROJECT_ROOT  = Path(__file__).resolve().parent.parent
DATA_ROOT     = PROJECT_ROOT / "data"
RAW_ROOT      = DATA_ROOT / "raw" / "Fatura"
ANNOTATIONS   = RAW_ROOT / "Annotations" / "layoutlm_HF_format"
IMAGES_ROOT   = RAW_ROOT / "images"

PROCESSED     = DATA_ROOT / "processed"
OUTPUTS       = PROJECT_ROOT / "outputs"
MODELS_DIR    = OUTPUTS / "models"
LOGS_DIR      = OUTPUTS / "logs"

MODEL_CHECKPOINT = "microsoft/layoutlmv3-base"
SEED             = 42
