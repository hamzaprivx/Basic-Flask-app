from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello, World! This is a test app for my lab.'

if __name__ == '__main__':
    # INTENTIONAL FLAW FOR CODACY TO CATCH (Matches your lab manual!)
    app.run(debug=True)