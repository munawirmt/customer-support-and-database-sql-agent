import subprocess
import time
import sys

print("🚀 Starting FastAPI Backend Server on port 8000...")
backend = subprocess.Popen(
    [sys.executable, "-m", "uvicorn", "src.main:app", "--host", "127.0.0.1", "--port", "8000"]
)

time.sleep(3)  # Backend സ്റ്റാർട്ട് ആകാൻ 3 സെക്കൻഡ് കാത്തിരിക്കുന്നു

print("🎨 Starting Streamlit Frontend UI on port 8501...")
frontend = subprocess.Popen(
    [sys.executable, "-m", "streamlit", "run", "frontend/app.py"]
)

try:
    backend.wait()
    frontend.wait()
except KeyboardInterrupt:
    print("\n🛑 Stopping servers...")
    backend.terminate()
    frontend.terminate()
