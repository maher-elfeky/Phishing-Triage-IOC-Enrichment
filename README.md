# 🎣 Phishing Triage & Simple IOC Checker (Python)

A beginner-friendly SOC project that shows how to analyze a suspicious phishing email, check malicious IPs and file hashes automatically using Python, and write a clear incident ticket.

---

## 🔄 How It Works (Workflow)
![Workflow](images/1_workflow.png)

---

## 🔍 Step 1: Email Header Inspection
We check the email headers to see if the sender is real or spoofed:
* **SPF / DKIM / DMARC:** Failed authentication checks.
* **Sender IP:** Extracted the real sending IP (`185.220.101.45`).

![Email Headers](images/2_email_headers.png)

---

## 🐍 Step 2: Automated IOC Check (Python)
Instead of checking every IP and file hash manually on websites, this simple Python script (`scripts/ioc_checker.py`) uses **VirusTotal** and **AbuseIPDB** APIs to check them in seconds.

![Python Script Output](images/3_python_output.png)

---

## 🎫 Step 3: SOC Incident Ticket
After confirming the threat, we document everything in `reports/Incident_Ticket.md` and block the indicators.

![Incident Summary](images/4_incident_summary.png)

---

## 📂 Project Files
* `scripts/ioc_checker.py` — Simple Python script to check IPs and hashes.
* `reports/Incident_Ticket.md` — Easy-to-read SOC incident report.
* `images/` — Screenshots of the workflow, headers, and script output.
