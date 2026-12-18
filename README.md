# Website Security Checker

A Python Flask-based web application that analyzes website security configurations, identifies common security header weaknesses, calculates a security score, and generates downloadable PDF reports.

## Project Overview

Website Security Checker is a cybersecurity educational project designed to help users understand basic website security configurations through automated checks.

Users can enter a website URL and view security findings through an interactive dashboard.

## Features

- Website HTTPS security verification
- SSL certificate validation
- Content Security Policy (CSP) detection
- HTTP Strict Transport Security (HSTS) detection
- MIME sniffing protection check
- Clickjacking protection check
- Referrer Policy detection
- Cookie security flag inspection
- Security score calculation
- Risk classification (Low, Medium, High)
- Scan history using SQLite
- Dashboard analytics
- Downloadable PDF security reports

## Technologies Used

- Python
- Flask
- HTML5
- CSS3
- SQLite
- Requests
- ReportLab

## Project Structure

```text
Website-Security-Checker/
│
├── app.py
├── scanner.py
├── report.py
├── database.py
├── requirements.txt
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Ajaygatreddi7/Website-Security-Checker.git
```

### 2. Open the project folder

```bash
cd Website-Security-Checker
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
python -m pip install reportlab
```

### 4. Run the application

```bash
python app.py
```

### 5. Open in your browser

```text
http://127.0.0.1:5000
```

## How It Works

1. Enter a website URL.
2. Click Scan Website.
3. The application checks selected security configurations.
4. It displays security findings and a calculated score.
5. Scan information is saved in the SQLite database.
6. Download a PDF report containing the findings.

## Risk Classification

| Score | Risk Level |
|---|---|
| 80–100 | Low Risk |
| 50–79 | Medium Risk |
| 0–49 | High Risk |

The score is an educational heuristic based on detected warnings and failures. It is not an official security rating or a comprehensive penetration test.

## Future Enhancements

- More detailed security checks
- Improved SSL/TLS analysis
- Graphical security analytics
- Scan comparison
- Enhanced PDF reports

## Disclaimer

This project is developed for educational purposes. Scan only websites that you own or have explicit authorization to assess. The tool performs basic configuration checks and does not guarantee that a website is secure.

## Developer

**Ajay Sai Kumar Gatreddi**

GitHub: https://github.com/Ajaygatreddi7
## Project Screenshots

### 1. Security Dashboard
![Security Dashboard](screenshots/dashboard.png)

### 2. Website Scan Results
![Scan Results](screenshots/scan-results.png)

### 3. Scan History
![Scan History](screenshots/scan-history.png)