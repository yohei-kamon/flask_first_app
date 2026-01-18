from flask import Flask

app = Flask(__name__)  # このファイル上で動く


@app.route("/")
def hello_world():
    return "Hello World????"


@app.route("/goodbye")
def good_bye():
    return "Good guyyyyy!!!"


@app.route("/user/<name>")
def user(name):
    return f"<h1>Hello! {name}</h1>"


if __name__ == "__main__":
    app.run(port=8000, debug=True)
