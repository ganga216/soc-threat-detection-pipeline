from collections import Counter

file = open("sample_logs.txt","r")

ips=[]

for line in file:

    if "Failed password" in line:

        words=line.split()

        ip=words[7]

        ips.append(ip)

counts=Counter(ips)

alert_file=open("alerts.txt","w")

for ip,count in counts.items():

    if count<=3:
        severity="LOW"
        score=20

    elif count<=7:
        severity="MEDIUM"
        score=60

    else:
        severity="HIGH"
        score=90

    mitre="T1110 - Brute Force"

    recommendation="Monitor activity"

    if severity=="HIGH":
        recommendation="Investigate source IP and consider blocking"

    report=f"""
===========================
INCIDENT REPORT
===========================

Source IP: {ip}

Failed Attempts: {count}

Severity: {severity}

Anomaly Score: {score}/100

Possible Threat:
Brute-force authentication attempt

MITRE ATT&CK:
{mitre}

Recommended Action:
{recommendation}

===========================

"""

    print(report)

    alert_file.write(report)

file.close()
alert_file.close()