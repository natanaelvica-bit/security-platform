🔐 Security Exploitation & Defense Platform
    A controlled security lab project that demonstrates web application vulnerabilities, automated attack simulation, and defensive mitigation techniques, designed for educational and portfolio purposes.

This project showcases an end-to-end security workflow:
build → exploit → detect → fix → validate.

🚀 Project Overview
This platform consists of:
A deliberately vulnerable web application
Automated attack scripts (Red Team)
Defensive security implementations (Blue Team)
Attack detection and logging
All experiments are performed locally in a controlled environment for ethical security learning.

🧠 Key Features

🔴 Red Team (Attack Simulation)
Automated SQL Injection testing (authentication bypass)
Automated XSS testing (reflected payloads)
Repeatable and script-based attacks (CLI tools)

🔵 Blue Team (Defense & Mitigation)
SQL Injection prevention using parameterized queries
XSS prevention using output escaping
Stored XSS mitigation for user-generated content
Input anomaly detection

📜 Security Monitoring
Centralized attack logging
Timestamped logs with endpoint and payload
Basic intrusion detection logic

🛠️ Technology Stack
Backend: Python, Flask
Database: SQLite
Security: OWASP Top 10 concepts
Attack Tools: Custom Python scripts
Environment: Localhost (Windows-friendly)

📁 Project Structure
security-platform/
├── attack_engine/
│   ├── xss_attack.py
│   ├── sqli_attack.py
│   ├── logs.txt
│   └── sqli_logs.txt
├── target_app/
│   ├── app.py
│   ├── users.db
│   └── security.log
└── README.md

▶️ How to Run the Project
1️⃣ Clone Repository
git clone <your-repo-url>
cd security-platform

2️⃣ Setup Virtual Environment
python -m venv venv
venv\Scripts\activate
pip install flask requests

3️⃣ Run Target Web Application
cd target_app
python app.py


Access the app at:

http://127.0.0.1:5000

🧪 Running Attack Simulations
🔴 XSS Attack
cd attack_engine
python xss_attack.py

🔴 SQL Injection Attack
python sqli_attack.py

📜 Viewing Security Logs
All detected suspicious inputs are logged in:
target_app/security.log

Example log entry:
[2025-01-01 14:32:10] /search | Payload: <script>alert('XSS')</script>

🧩 Security Workflow Demonstrated
Build a vulnerable application
Identify attack surface
Automate exploitation
Apply security fixes
Re-test to validate mitigation
Log and analyze attack attempts
This mirrors real-world secure software development practices.

⚠️ Ethical Disclaimer
This project is intended strictly for educational purposes.
All attacks are executed only on a self-built local application
No external systems or third-party services are targeted
No real user data is involved

⚠️ Do NOT use these techniques on systems you do not own or have permission to test.

📌 Learning Outcomes
Practical understanding of OWASP Top 10
Hands-on experience with secure coding
Real-world security testing mindset
Red Team & Blue Team perspective

👨‍💻 Author

Natanael Vica Euaggelion
Information Technology Student
Security Engineering & Secure Backend Enthusiast

⭐ Final Note
This project demonstrates not only how vulnerabilities occur,
but how they should be professionally mitigated and validated.