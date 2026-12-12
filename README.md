# DevSecOps CI/CD Security Gatekeeper

An automated CI/CD security pipeline built with **GitHub Actions**, **Bandit (SAST)**, and **Trivy (SCA)** that automatically scans Python source code and dependencies on every push and pull request—blocking builds if Medium/High/Critical vulnerabilities are detected.

## Architecture & Workflow

```text
Developer Push / PR ──► GitHub Actions Trigger
                           ├──► SAST Job (Bandit): Scans Python code for security flaws (-ll threshold)
                           └──► SCA Job (Trivy): Scans requirements.txt for HIGH/CRITICAL CVEs
                                      │
                                      ▼
                         [Vulnerabilities Found?]
                           ├── YES ──► ❌ Build Blocked (Exit Code 1)
                           └── NO  ──► ✅ Build Passed (Safe to Merge)
```

## Real Vulnerabilities Caught & Remediated
1. **Command Injection (CWE-78 / Bandit B602):** Replaced unsafe `subprocess.call(..., shell=True)` with `subprocess.run([...], check=True)` using list arguments.
2. **Hardcoded Secrets:** Removed hardcoded API keys and migrated secret handling to environment variables (`os.getenv`).
3. **Vulnerable Dependencies (SCA):** Upgraded outdated `flask` and `requests` versions flagged with CVEs to patched releases (`flask==3.1.0`, `requests==2.32.3`).

## Tech Stack
- **CI/CD:** GitHub Actions
- **SAST:** Bandit (Python)
- **SCA:** Aqua Security Trivy
- **Language:** Python 3.11