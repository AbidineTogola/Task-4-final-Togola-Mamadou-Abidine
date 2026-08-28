from flask import Flask, render_template, jsonify, request
from modules.password_checker import check_password
from modules.user_checker import check_user_practices
from modules.system_checker import check_system_updates
app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/check_password", methods=["POST"])
def check_password_route():
    data = request.get_json()
    password = data.get("password")
    result = check_password(password)
    return jsonify(result)

@app.route("/check_users", methods=["POST"])
def check_users_route():
    data = request.get_json()
    result = check_user_practices(data)
    return jsonify(result)

@app.route("/check_system", methods=["POST"])
def check_system_route():
    result = check_system_updates()
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
    