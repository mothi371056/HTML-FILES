from flask import Flask

app = Flask(_name_)

@app.route('/')
def hello():
    return 'Hello, World! This is running on Google App Engine.'

# This block is for local testing
if _name_ == '_main_':
    app.run(host='127.0.0.1', port=5000, debug=True)