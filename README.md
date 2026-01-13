# 🔐 Suspicious URL Detector

A lightweight cybersecurity project that analyzes URLs to identify potentially **malicious or suspicious links** using rule-based and heuristic checks.

> ⚠️ **Disclaimer**  
> This project is for educational and portfolio purposes only.  
> It does not replace enterprise-grade security tools or real-time threat intelligence systems.

---

## 📌 Project Overview

Phishing and malicious URLs are a common attack vector used in cybercrime.  
This project demonstrates how suspicious URLs can be detected by analyzing structural and textual patterns commonly associated with malicious links.

The detector evaluates URLs based on multiple risk indicators and provides a simple **risk assessment output**.

---

## 🧠 Detection Logic

The URL is analyzed using heuristic rules such as:

- Presence of IP addresses instead of domain names
- Excessive URL length
- Use of special characters (`@`, `-`, multiple subdomains)
- Suspicious keywords (e.g., `login`, `verify`, `secure`)
- Abnormal use of HTTPS / redirection patterns

Each indicator contributes to a cumulative **risk score**.

---

## 🚀 Features

- Rule-based URL analysis
- Risk scoring for suspicious patterns
- Command-line interface
- Easy to extend with additional checks
- Beginner-friendly cybersecurity project

---

## 🗂️ Project Structure

suspicious-url-detector/
│
├── checker.py
└── README.md

yaml
Copy code

---

## ▶️ How to Run

```bash
python checker.py
