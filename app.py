from flask import Flask, render_template

app = Flask(__name__)

reasons = [
    "You are my safest place ❤️",
    "You are my everything 💻✨",
    "You make my bad days better 😊",
    "You respect my dreams 💕",
    "You feel like home kannaya 🫶"

]

@app.route("/")
def home():
    return render_template("index.html", reasons=reasons)

if __name__ == "__main__":
    app.run(debug=True)
