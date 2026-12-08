import subprocess

# Intentional security flaws for SAST testing
API_KEY = "sk-live-1234567890-super-secret"


def run_command(user_input):
    # Dangerous: shell=True allows Command Injection
    subprocess.call(user_input, shell=True)
