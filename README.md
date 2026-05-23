# SOC Threat Detection Pipeline

## Overview

SOC Threat Detection Pipeline is a Python-based cybersecurity project designed to analyze Linux authentication logs and detect suspicious brute-force behavior.  

The project simulates a simplified SOC (Security Operations Center) detection workflow by processing authentication events, identifying repeated failed login attempts, classifying threat severity, assigning anomaly scores, mapping activity to MITRE ATT&CK techniques, and generating automated incident reports.

---

# Features

- Authentication log analysis
- Failed SSH login detection
- Source IP extraction
- Repeated authentication failure detection
- Severity classification (LOW / MEDIUM / HIGH)
- Anomaly scoring system
- MITRE ATT&CK mapping
- Automated incident report generation
- Alert storage in output file

---

# Technologies Used

- Python
- Linux Authentication Logs
- Collections Module (`Counter`)
- MITRE ATT&CK Framework

---

# Project Workflow

```text
Authentication Logs
        ↓
Event Filtering
        ↓
IP Extraction
        ↓
Attempt Counting
        ↓
Severity Classification
        ↓
Anomaly Scoring
        ↓
MITRE ATT&CK Mapping
        ↓
Incident Report Generation
```

---

# Detection Logic

The analyzer processes authentication logs and identifies repeated failed login attempts.

Thresholds used:

| Attempts | Severity |
|----------|-----------|
| 1 – 3 | LOW |
| 4 – 7 | MEDIUM |
| 8+ | HIGH |

Anomaly scoring:

| Attempts | Score |
|----------|-------|
| 1 – 3 | 20/100 |
| 4 – 7 | 60/100 |
| 8+ | 90/100 |

---

# MITRE ATT&CK Mapping

| Technique ID | Technique |
|--------------|-----------|
| T1110 | Brute Force |

The project maps repeated failed authentication attempts to MITRE ATT&CK brute-force behavior.

---

# Sample Detection Output

```text
===========================

INCIDENT REPORT

===========================

Source IP: 192.168.1.25

Failed Attempts: 8

Severity: HIGH

Anomaly Score: 90/100

Possible Threat:
Brute-force authentication attempt

MITRE ATT&CK:
T1110 - Brute Force

Recommended Action:
Investigate source IP and consider blocking

===========================
```

---

# Project Structure

```text
soc-threat-detection-pipeline/
│
├── analyzer.py
├── sample_logs.txt
├── alerts.txt
├── README.md
└── screenshots/
```

---

# Future Improvements

- Real-time log monitoring
- Threat intelligence integration
- IP reputation lookup
- Dashboard visualization
- Email alerting
- Machine learning-based anomaly detection
- SIEM integration

---

# Learning Outcomes

Through this project, the following cybersecurity concepts were explored:

- SOC monitoring workflow
- Log analysis
- Threat detection engineering
- Authentication attack detection
- MITRE ATT&CK mapping
- Incident response fundamentals
- Security event prioritization

---

# Disclaimer

This project was developed strictly for educational and defensive cybersecurity purposes.
