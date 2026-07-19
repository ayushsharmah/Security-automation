log_line ="  ERROR | USER: ayushsharma@gmail.com | FILE : secret_report.pdf | ACTION : UPLOAD "

cleaned = log_line.strip()
print("stripped",cleaned)

lowered = cleaned.lower()
print("lowered:",lowered)

uppered=("uppered:",cleaned.upper())

masked=cleaned.replace("ayushsharma@gmail.com","****@***.com")
print("masked",masked)

parts=cleaned.split("|")
print("parts",parts)

if "UPLOAD" in cleaned:
    print("ALERT:UPLOAD ACTION DETECTED")

user="ayush"
action="UPLOAD"
file_name="secret.pdf"

alert=f"[ALERT].user'{user}',attempted to {action},the file{file_name}"


if "pdf" in file_name:
 print("sensitive file type detected")
new_alert=alert.replace("[ALERT]","WARNING")

print(new_alert)









