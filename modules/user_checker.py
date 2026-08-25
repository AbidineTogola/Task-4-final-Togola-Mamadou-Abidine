def check_user_practices(responses):

    """Calcule un score de risque utilisateur en fonction de ses réponses (dict).

    Exemple d'entrées : {'shares_password': False, 'clicks_unknown_links':
    False, 'locks_screen': True}
    """
    score = 100

    if responses.get("shares_password"):
        score -= 35
    if responses.get("clicks_unknown_links"):
        score -= 40
    if not responses.get("locks_screen"):
        score -= 25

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

    return {"user_score": score, "risk_level": level, "color": color, "method": "self-reported"}