from flask import Flask, request, config, render_template

app = Flask(__name__)

lees_bestand = open("pagecontents.txt", "r")
geleesde_bestand = lees_bestand.read()

@app.route("/")
def hello_world():
    return  render_template("text-template.html", quote_text=geleesde_bestand)