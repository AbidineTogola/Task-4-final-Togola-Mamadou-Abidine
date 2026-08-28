def check_user_practices(responses):
    score = 100

    if responses.get("shares_password"):
        score -= 25
    if responses.get("clicks_unknown_links"):
        score -= 25
    if not responses.get("locks_screen"):
        score -= 15
    if responses.get("stores_passwords_plain_text"):
        score -= 20
    if responses.get("uses_unknown_usb"):
        score -= 20
    if responses.get("no_identity_verification"):
        score -= 15

    score = max(0, score)

    if score >= 80:
        level = "Safe"
        color = "#2ecc71"
    elif score >= 50:
        level = "Moderate Risk"
        color = "#f1c40f"
    else:
        level = "High Risk"
        color = "#e74c3c"

    return {
        "user_score": score,
        "risk_level": level,
        "color": color,
        "method": "self-reported",
    }