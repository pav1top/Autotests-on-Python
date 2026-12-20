"""Runtime configuration resolved from environment variables."""

import os

BASE_URL = os.getenv("BASE_URL", "https://jsonplaceholder.typicode.com")
DEFAULT_TIMEOUT = int(os.getenv("DEFAULT_TIMEOUT", "10"))
