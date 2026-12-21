from flask import Flask

app = Flask(__name__)

@app.route('/welcome')
def welccome9():
    return f"<center><big> welccome to Flaaskapp </big><,/center>"

if __name__ == '__main__':
    app.run(debug=True)