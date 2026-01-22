from flask import Flask, send_from_directory

app = Flask(__name__)

# Provided code snippet
s = "hgfghh"
print(s)  # prints to console when the server starts

@app.route('/')
def index():
    # Serve the static index.html file
    return send_from_directory('.', 'index.html')

@app.route('/message')
def message():
    # Return the string from the snippet as a simple response
    return s

if __name__ == '__main__':
    app.run(debug=True)