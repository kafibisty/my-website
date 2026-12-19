from flask import Flask, render_template

app = Flask(__name__)
SITE_NAME = "আমার প্রথম সাইট"

@app.route("/")
def home():
    return render_template("home.html", site_name=SITE_NAME)

if __name__ == "__main__":
    app.run(debug=True)