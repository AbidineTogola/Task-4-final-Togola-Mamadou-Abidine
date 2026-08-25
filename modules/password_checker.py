COMMON_PASSWORDS = [
    "123456", "password", "123456789", "12345", "12345678",
    "qwerty", "1234567", "111111", "1234567890", "123123",
    "abc123", "1234", "iloveyou", "1q2w3e4r", "000000",
    "azerty", "qwertyuiop", "letmein", "admin", "welcome",
    "monkey", "login", "princess", "sunshine", "football",
    "dragon", "master", "passw0rd", "trustno1", "starwars",
]

def check_password(password):
    length = len(password)
    if length == 0:
        return {
            "strength": 0,
            "remarks": "Enter a password",
            "lower": 0,
            "upper": 0,
            "numbers": 0,
            "special": 0,
            "color": "#888888",
        }

    lower_count = sum(1 for c in password if c.islower())
    upper_count = sum(1 for c in password if c.isupper())
    num_count = sum(1 for c in password if c.isdigit())
    special_count = sum(1 for c in password if not c.isalnum())

    types_count = sum(
        [lower_count > 0, upper_count > 0, num_count > 0, special_count > 0]
    )

    score = 0
    if length >= 8:
        score += 1
    if length >= 12:
        score += 1
    if length >= 16:
        score += 1
    if types_count >= 3:
        score += 1

    if password.lower() in COMMON_PASSWORDS:
        score = 0

    if score <= 1:
        remarks = "Very Weak"
        color = "#e74c3c"
    elif score == 2:
        remarks = "Weak"
        color = "#e67e22"
    elif score == 3:
        remarks = "Strong"
        color = "#f1c40f"
    else:
        remarks = "Very Strong"
        color = "#2ecc71"

    return {
        "strength": score,
        "remarks": remarks,
        "lower": lower_count,
        "upper": upper_count,
        "numbers": num_count,
        "special": special_count,
        "color": color,
    }