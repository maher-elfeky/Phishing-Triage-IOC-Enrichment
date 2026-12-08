import requests

# Put your free API keys here
VT_API_KEY = "YOUR_VIRUSTOTAL_KEY"
ABUSE_API_KEY = "YOUR_ABUSEIPDB_KEY"

def check_ip(ip):
    url = "https://api.abuseipdb.com/api/v2/check"
    headers = {"Key": ABUSE_API_KEY, "Accept": "application/json"}
    params = {"ipAddress": ip}
    
    res = requests.get(url, headers=headers, params=params).json()
    score = res["data"]["abuseConfidenceScore"]
    print(f"[AbuseIPDB] IP: {ip} -> Abuse Score: {score}%")

def check_hash(file_hash):
    url = f"https://www.virustotal.com/api/v3/files/{file_hash}"
    headers = {"x-apikey": VT_API_KEY}
    
    res = requests.get(url, headers=headers).json()
    malicious = res["data"]["attributes"]["last_analysis_stats"]["malicious"]
    print(f"[VirusTotal] Hash: {file_hash} -> Malicious Detections: {malicious}")

# Run the checks
print("--- Starting Simple IOC Check ---")
check_ip("185.220.101.45")
check_hash("44d88612fea8a8f36de82e1278abb02f")
