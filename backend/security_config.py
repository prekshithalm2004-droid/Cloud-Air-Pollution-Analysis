
import os
from dotenv import load_dotenv

load_dotenv()

# Application security configuration

DEBUG_MODE = os.getenv("FLASK_DEBUG", "false").lower() == "true"

SECRET_KEY = os.getenv("SECRET_KEY")

MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # 5 MB

JSON_SORT_KEYS = False


def get_security_status():
    return {
        "debug_mode": DEBUG_MODE,
        "secret_key_configured": bool(SECRET_KEY),
        "maximum_request_size": "5 MB"
    }


if __name__ == "__main__":
    print("Security Configuration")
    print("----------------------")
    print(get_security_status())
