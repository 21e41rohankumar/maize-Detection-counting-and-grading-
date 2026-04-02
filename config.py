# config.py
import os
from dotenv import load_dotenv

load_dotenv()

ROBOFLOW_API_KEY = os.environ.get("ROBOFLOW_API_KEY")
