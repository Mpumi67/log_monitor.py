# Log Monitoring Script - Beginner Cybersecurity Project
# Nompumelelo Zulu

print("=== Log Monitor Started ===")

failed_attempts = 3

if failed_attempts >= 3:
    print("Alert: Multiple failed login attempts detected!")
else:
    print("System secure. No suspicious activity.")
