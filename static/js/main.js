const passwordInput = document.getElementById("password-input");
const passwordCard = document.getElementById("card-password");
const passwordBadge = document.getElementById("password-badge");
const passwordFill = document.getElementById("password-fill");

passwordInput.addEventListener("input", async () => {
    const password = passwordInput.value;

    if (password.length === 0) {
        passwordBadge.textContent = "—";
        passwordFill.style.width = "0%";
        passwordFill.style.background = "var(--border)";
        passwordCard.dataset.state = "idle";
        return;
    }

    const response = await fetch("/check_password", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ password: password }),
    });

    const result = await response.json();

    passwordBadge.textContent = result.remarks;
    passwordFill.style.width = (result.strength / 4) * 100 + "%";
    passwordFill.style.background = result.color;

    if (result.strength >= 3) {
        passwordCard.dataset.state = "good";
    } else if (result.strength === 2) {
        passwordCard.dataset.state = "warn";
    } else {
        passwordCard.dataset.state = "bad";
    }

    document.getElementById("metric-lower").textContent = result.lower;
    document.getElementById("metric-upper").textContent = result.upper;
    document.getElementById("metric-numbers").textContent = result.numbers;
    document.getElementById("metric-special").textContent = result.special;
});

document.getElementById("toggle-password").addEventListener("click", () => {
    const isHidden = passwordInput.type === "password";
    passwordInput.type = isHidden ? "text" : "password";
});


const systemCard = document.getElementById("card-system");
const scanSystemBtn = document.getElementById("scan-system");

scanSystemBtn.addEventListener("click", async () => {
    scanSystemBtn.disabled = true;
    scanSystemBtn.textContent = "Scanning...";

    const response = await fetch("/check_system", { method: "POST" });
    const result = await response.json();

    document.getElementById("system-badge").textContent = result.status;
    document.getElementById("system-count").textContent = result.pending_updates;

    const list = document.getElementById("system-packages");
    list.innerHTML = "";
    (result.packages || []).forEach((pkg) => {
        const li = document.createElement("li");
        li.textContent = pkg;
        list.appendChild(li);
    });

    document.getElementById("system-result").hidden = false;

    if (result.status === "Secure") {
        systemCard.dataset.state = "good";
    } else if (result.status === "Action Required") {
        systemCard.dataset.state = "bad";
    } else {
        systemCard.dataset.state = "warn";
    }

    scanSystemBtn.disabled = false;
    scanSystemBtn.textContent = "Run scan";
});



const userCard = document.getElementById("card-user");
const scanUserBtn = document.getElementById("scan-user");

scanUserBtn.addEventListener("click", async () => {
    const payload = {
        shares_password: document.getElementById("chk-shares-password").checked,
        clicks_unknown_links: document.getElementById("chk-clicks-links").checked,
        locks_screen: document.getElementById("chk-locks-screen").checked,
    };

    const response = await fetch("/check_users", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
    });

    const result = await response.json();

    document.getElementById("user-badge").textContent = result.risk_level;
    document.getElementById("user-score").textContent = result.user_score;
    document.getElementById("user-result").hidden = false;

    if (result.user_score >= 80) {
        userCard.dataset.state = "good";
    } else if (result.user_score >= 50) {
        userCard.dataset.state = "warn";
    } else {
        userCard.dataset.state = "bad";
    }
});