from flask import Flask, request, redirect, url_for

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    return '''
        <h2>Geef je naam in</h2>
        <form action="/greet" method="get">
            Voornaam: <input type="text" name="voornaam"><br><br>
            Familienaam: <input type="text" name="familienaam"><br><br>
            <input type="submit" value="Verstuur">
        </form>
    '''

@app.route('/greet', methods=['GET'])
def greet():
    voornaam = request.args.get('voornaam', '')
    familienaam = request.args.get('familienaam', '')

    return f"<h1>Hallo, {voornaam} {familienaam}</h1>"