def check_url(url):
    suspicious_signs = []

    keywords = ["login", "verify", "update", "secure", "account"]
    for word in keywords:
        if word in url.lower():
            suspicious_signs.append("Contains phishing keyword")

    if url.count("-") > 2:
        suspicious_signs.append("Too many hyphens")

    if url.startswith("http://") and not url.startswith("https://"):
        suspicious_signs.append("Not using HTTPS")

    if suspicious_signs:
        print("⚠️ Suspicious URL detected")
        for sign in suspicious_signs:
            print("-", sign)
    else:
        print("✅ URL looks safe")


print("Suspicious URL Detector")
user_url = input("Enter a URL: ")
check_url(user_url)
