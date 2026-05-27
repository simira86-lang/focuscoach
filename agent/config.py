import os
from dotenv import load_dotenv

load_dotenv()

# Backend server address
API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

# How often to check active window (seconds)
POLL_INTERVAL = 5

# Child being monitored
CHILD_ID = int(os.getenv("CHILD_ID", "1"))

# School hours (24hr format)
SCHOOL_START = int(os.getenv("SCHOOL_START", "8"))
SCHOOL_END = int(os.getenv("SCHOOL_END", "15"))

# Break time — monitoring pauses during this window
BREAK_START = int(os.getenv("BREAK_START", "12"))
BREAK_END = int(os.getenv("BREAK_END", "13"))