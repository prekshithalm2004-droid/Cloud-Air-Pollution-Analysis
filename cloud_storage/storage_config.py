import os
from pathlib import Path

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Local storage directory
LOCAL_STORAGE_PATH = PROJECT_ROOT / "datasets"

# Cloud storage configuration
CLOUD_PROVIDER = os.getenv(
    "CLOUD_PROVIDER",
    "google_cloud"
)

CLOUD_BUCKET_NAME = os.getenv(
    "CLOUD_BUCKET_NAME"
)

# Check storage configuration
def get_storage_status():

    if CLOUD_BUCKET_NAME:
        return {
            "provider": CLOUD_PROVIDER,
            "status": "Cloud configuration available",
            "bucket": CLOUD_BUCKET_NAME
        }

    return {
        "provider": CLOUD_PROVIDER,
        "status": "Local storage mode",
        "bucket": None
    }


if __name__ == "__main__":
    print("Cloud Storage Configuration")
    print("---------------------------")
    print(get_storage_status())