from flask import Flask, render_template, url_for

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("new_main.html")


if __name__ == "__main__":
    app.run()
    url_for("static", filename="new.js")
    url_for("static", filename="new.css")
