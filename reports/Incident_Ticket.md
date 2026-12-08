# 🎫 SOC Incident Ticket: Phishing Email

* **Ticket ID:** INC-2026-0891
* **Severity:** High
* **Status:** Closed (Blocked)

## 1. What Happened?
A user reported a suspicious email pretending to be PayPal support asking for urgent account verification.

## 2. Findings
* **Fake Sender:** `support@paypa1-alert.com`
* **Email Security Checks:** SPF = FAIL, DKIM = NONE, DMARC = FAIL
* **Sender IP (`185.220.101.45`):** 100% Abuse Score on AbuseIPDB.
* **Attachment Hash (`44d88612fea8a8f36de82e1278abb02f`):** Flagged as Malicious by 54 antivirus engines on VirusTotal.

## 3. Actions Taken
1. Deleted the phishing email from all user inboxes.
2. Blocked the sender IP on the firewall.
3. Blocked the fake domain on the email gateway.
