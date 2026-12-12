import os
import subprocess

# Safe: Secrets should always come from environment variables
API_KEY = os.getenv("API_KEY")

def run_command(message):
    # Safe: Passing arguments as a list with shell=False prevents Command Injection
    subprocess.run(["echo", message], check=True)