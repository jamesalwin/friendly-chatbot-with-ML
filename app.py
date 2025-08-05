from flask import Flask, render_template, request
from model import get_bot_response

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def get_response():
    user_input = request.form["msg"]
    return get_bot_response(user_input)

if __name__ == "__main__":
    app.run(debug=True)
