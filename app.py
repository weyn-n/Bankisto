from flask import Flask, render_template
from auth.routes import auth_bp

app = Flask(__name__)
app.register_blueprint(auth_bp)


@app.route("/")
def landing():
    return render_template("landing.html")


@app.route("/auth")
def auth():
    return render_template("auth.html")


if __name__ == "__main__":
    app.run(debug=True)