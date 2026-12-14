import os
import sys
import webbrowser
from subprocess import Popen, CREATE_NEW_CONSOLE
import time

# Get the directory of this script
script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)

print(f"Working directory: {os.getcwd()}")
print(f"Python: {sys.executable}")

# Start Flask app in a new console window
Popen(
    [sys.executable, "app.py"],
    cwd=script_dir,
    creationflags=CREATE_NEW_CONSOLE
)

# Wait for server to start
time.sleep(4)

# Open browser
webbrowser.open("http://127.0.0.1:5000")
print("Browser opened. The app should be available at http://127.0.0.1:5000")
