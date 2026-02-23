import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Settings:
    # Use a dedicated default test port to avoid collisions with unrelated local services.
    base_url: str = os.getenv("BASE_URL", "http://127.0.0.1:18080")
    admin_user: str = os.getenv("ADMIN_USER", "admin")
    admin_pass: str = os.getenv("ADMIN_PASS", "admin")
    viewer_user: str = os.getenv("VIEWER_USER", "viewer")
    viewer_pass: str = os.getenv("VIEWER_PASS", "viewer")
    timeout: int = int(os.getenv("HTTP_TIMEOUT", "15"))

settings = Settings()
