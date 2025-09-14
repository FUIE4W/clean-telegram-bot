import os
import environ
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

env = environ.Env()
environ.Env.read_env(os.path.join(BASE_DIR, ".env"))
TOKEN_API = env("TOKEN_API")
CLEAN_API_URL = env("CLEAN_API_URL")
