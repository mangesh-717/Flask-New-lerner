from flask import Flask , render_template , request


app = Flask(__name__)



# Route to authenticate user and generate JWT
@app.route('/login')
def login():
    return 'Hello world'

if __name__ == '__main__':
    app.run(debug=True)
