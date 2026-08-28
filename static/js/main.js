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

function updateCheckRow(elementId, checkResult) {
    const badge = document.getElementById(elementId);
    const status = checkResult.status || "Unknown";
    badge.textContent = status;
    badge.dataset.status = status === "Secure" ? "good" : "bad";
    return status === "Secure";
}

scanSystemBtn.addEventListener("click", async () => {
    scanSystemBtn.disabled = true;
    scanSystemBtn.textContent = "Scanning...";

    const response = await fetch("/check_system", { method: "POST" });
    const result = await response.json();

    const updatesOk = updateCheckRow("check-updates-badge", result.updates);
    const firewallOk = updateCheckRow("check-firewall-badge", result.firewall);
    const encryptionOk = updateCheckRow("check-encryption-badge", result.encryption);
    const adminOk = updateCheckRow("check-admin-badge", result.admin_accounts);

    document.getElementById("system-count").textContent = result.updates.pending_updates;

    const list = document.getElementById("system-packages");
    list.innerHTML = "";
    (result.updates.packages || []).forEach((pkg) => {
        const li = document.createElement("li");
        li.textContent = pkg;
        list.appendChild(li);
    });

    document.getElementById("system-result").hidden = false;

    const allSecure = updatesOk && firewallOk && encryptionOk && adminOk;
    document.getElementById("system-badge").textContent = allSecure ? "Secure" : "Action Required";
    systemCard.dataset.state = allSecure ? "good" : "bad";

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
        stores_passwords_plain_text: document.getElementById("chk-plain-text-passwords").checked,
        uses_unknown_usb: document.getElementById("chk-unknown-usb").checked,
        no_identity_verification: document.getElementById("chk-no-identity-check").checked,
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