 phishing-url-detector
Heuristic Phishing URL Detector and Risk Scoring Engine in Python
🎣 Heuristic Phishing URL Detector & Risk Scoring Engine

A modular Python security tool that parses URLs using urllib.parse, evaluates common phishing indicators, and calculates a weighted risk score to classify URLs as Safe, Suspicious, or Dangerous.

 🔍 Detection Heuristics & Weighted Scoring
The core detection engine (written from scratch in Python) evaluates four distinct phishing signals:

1. Suspicious Social-Engineering Keywords (+5 per match): Flags deceptive credential-harvesting terms (login, signin, verify, verification, etc.).
2. Excessive Subdomain Depth (+20): Parses the hostname via urllib.parse.urlparse() and flags domains with more than 3 subdomains (parts = hostname.split(".")).
3. Abnormal URL Length (+10 to +75): Scores obfuscated, overly long URLs (>= 50 chars: +75, >= 30 chars: +50, >= 20 chars: +30).
4. Obfuscation & Redirection Characters (+10 per match): Detects @ symbol credential-masking tricks and .. directory/path anomalies.

 Risk Classification Thresholds
- Score >= 100: ALERT! URL is dangerous
- Score >= 80: URL is suspicious
- Score < 80: Low risk / Not suspicious

 🏗️ Architecture & Credits
- Core URL Parsing, Heuristic Checks & Risk-Scoring Engine: Written 100% from scratch in Python (urlcheck core logic.py).
- Terminal Analyzing Animation: Added with AI assistance for cleaner CLI user experience.
- ANALYZING SUSPICIOUS URL
- <img width="1352" height="276" alt="Checking with suspicious URL" src="https://github.com/user-attachments/assets/77090118-86a3-4b78-ac6f-74951c106149" />
- ANALYZING LEGITMATE URL
- <img width="1361" height="275" alt="Checking with non_suspicious URL" src="https://github.com/user-attachments/assets/99dd10a0-37fd-4c0c-a851-1c86498c9ab0" />




