from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"

@app.route("/greet")
def greeting_name():
    searchword = request.args.get('key', '')
    return f"Hello {searchword}"