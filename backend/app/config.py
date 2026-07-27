import torch

# =========================================
# DEVICE CONFIGURATION
# =========================================

DEVICE = torch.device(
    "cuda" if torch.cuda.is_available()
    else "cpu"
)

# =========================================
# MODEL PATH
# =========================================

MODEL_PATH = "model/skin_model.pt"

# =========================================
# ALLOWED IMAGE TYPES
# =========================================

ALLOWED_EXTENSIONS = {
    "jpg",
    "jpeg",
    "png"
}

# =========================================
# MAXIMUM FILE SIZE
# 5 MB
# =========================================

MAX_FILE_SIZE = 5 * 1024 * 1024