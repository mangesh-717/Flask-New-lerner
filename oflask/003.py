# freatching data from form 


from flask import Flask , render_template , request
import bcrypt
import mysql.connector as mc

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/register',methods=['GET','POST'])
def register():
    if request.method=='POST':
        first_name=request.form.get('name')
        lastname=request.form.get('lastname')
        email=request.form.get('email')
        phone=request.form.get('phone')
        username=request.form.get('username')
        password=request.form.get('password')
        account_type=request.form.get('account-type')
        print(first_name,lastname,email,phone,username,password,account_type)
    
    return render_template('register.html')

if __name__ == '__main__':
    app.run(debug=True)
