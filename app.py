from flask import Flask, request
import os

app = Flask(__name__)

@app.route("/ping")
def ping():
    ip = request.args.get("ip")
    return os.popen(f"ping -c 1 {ip}").read()  # 🚨 Command Injection

@app.route("/greet")
def greet():
    name = request.args.get("name")
    return f"<h1>Hello {name}</h1>"  # 🚨 XSS

if __name__ == "__main__":
    app.run(debug=True)