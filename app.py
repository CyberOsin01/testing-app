from flask import Flask, request
import os

app = Flask(__name__)

@app.route('/')
def index():
    return '''
        <h1>Vulnerable App</h1>
        <form method="post" action="/ping">
            <input name="host">
            <input type="submit" value="Ping">
        </form>
    '''

@app.route('/ping', methods=['POST'])
def ping():
    host = request.form['host']
    # Vulnerability: Command Injection risk!
    output = os.popen(f"ping -c 1 {host}").read()
    return f"<pre>{output}</pre>"

if __name__ == '__main__':
    app.run(debug=True)
