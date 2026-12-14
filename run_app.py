import webbrowser
import subprocess
import time
import os
import sys

# Change to project directory
project_dir = "c:/Users/91720/OneDrive/Desktop/pcos_project"
os.chdir(project_dir)

print(f"Starting Flask app from: {os.getcwd()}")

# Create a batch file to run the app
batch_content = """@echo off
cd /d c:\\Users\\91720\\OneDrive\\Desktop\\pcos_project
python app.py
"""

with open("run_flask.bat", "w") as f:
    f.write(batch_content)

# Run Flask app using the batch file - don't capture output
subprocess.Popen(
    ["cmd", "/c", "start", "", "python", "app.py"],
    cwd=project_dir,
    creationflags=subprocess.CREATE_NEW_CONSOLE
)

# Wait for server to start
print("Waiting for server to start...")
time.sleep(5)

# Open browser
webbrowser.open("http://127.0.0.1:5000")
print("Browser opened. The app should be available at http://127.0.0.1:5000")
print("If the page doesn't load, please run this command in your terminal:")
print("cd c:\\Users\\91720\\OneDrive\\Desktop\\pcos_project && python app.py")

