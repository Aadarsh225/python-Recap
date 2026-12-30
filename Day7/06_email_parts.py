# Ask for an email address. Clean it with strip() and lower(), then print the username and the domain.
# Check: "  Bruce@Example.COM " gives bruce and example.com
email = input("Enter your email address:")
clean_email = email.strip().lower()
username, domain = clean_email.split("@")
print(f"Username: {username}")
print(f"Domain: {domain}")

