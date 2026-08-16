# IRTool - Incident Response Tool

IRTool is a Python-based incident response and security log analysis tool designed to identify suspicious activity from security logs and generate structured incident reports.

## Features

- Parses security incident logs
- Detects failed login activity
- Detects port scanning
- Detects privilege escalation
- Classifies threats by severity
- Provides threat statistics
- Generates automated incident reports
- Provides investigation recommendations

## Project Structure

IRTool/
├── analyzer.py
├── detector.py
├── parser.py
├── report.py
├── utils.py
├── logs/
│   └── incident.log
└── reports/
    └── incident_report.txt

## Detection Capabilities

### Brute Force Attempts
Detects failed login events and classifies them as high-severity activity.

### Port Scanning
Identifies port scanning events and classifies them as medium-severity activity.

### Privilege Escalation
Identifies privilege escalation events and classifies them as critical-severity activity.

## How It Works

Incident Log
    ↓
Parser
    ↓
Detector
    ↓
Analysis
    ↓
Report Generator
    ↓
Incident Response Report

## Requirements

- Python 3.x

No external Python packages are required.

## Usage

Run the analyzer from the project directory:

python analyzer.py

The tool analyzes:

logs/incident.log

and generates:

reports/incident_report.txt

## Report Contents

The generated report contains:

- Threat type
- Severity
- Source IP
- Timestamp
- Event details
- Investigation recommendation
- Severity statistics
- Threat type statistics

## Purpose

This project demonstrates practical skills in:

- Python programming
- Security log analysis
- Incident detection
- Incident response
- Threat classification
- Security reporting
- Basic SOC analyst workflows

## Disclaimer

This project is intended for educational and authorized security analysis purposes.
