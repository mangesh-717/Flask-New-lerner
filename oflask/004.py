from flask import Flask , render_template , request,redirect
import bcrypt
from model import connector
obj=connector()

app = Flask(__name__)
import encoding_authenticating
# Route to authenticate user and generate JWT
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login',methods=['GET','POST'])
def login():
    if request.method=='POST':
        username=request.form.get('username')
        password=request.form.get('password')
        d=obj.checking_validations(username)
        if d:   
            print(d)
            # priverifying_pass(bytes(b'$2b$12$6oxyGcWFUSINyw6b5bMRIuxcEy3Y4Qlt.ZyLgLliX8Xx.UjKpswzi'),'Sathe@717'))

            hash_pass=encoding_authenticating.verifying_pass(password,bytes(d[-1].encode('utf-8')))
            if hash_pass:
                return "successfully login"
        else:
            message="Account doesn't exist please go to registration"
            return render_template('index.html',message=message)
    return render_template('login.html')

@app.route('/register',methods=['GET','POST'])
def register():
    if request.method=='POST':
        first_name=request.form.get('name')
        lastname=request.form.get('lastname')
        email=request.form.get('email')
        address=request.form.get('Address')
        phone=request.form.get('phone')
        username=request.form.get('username')
        password=request.form.get('password')
        hash_pass=encoding_authenticating.hash_password(password)
        # qry=f"call Employee_sp_insertion('{firstname}', '{lastname}', '{email}', '{username}', '{phon}', '{Address}', '{password}');"
        # obj.insertion_data(first_name,lastname,address,email,username,phone,hash_pass)

        obj.insertion_data(first_name,lastname,address,email,username,phone,hash_pass)
        print(first_name,lastname,email,username,phone,address,hash_pass)
        # print(first_name,lastname,email,phone,username,password,address,hash_pass)
    return render_template('register.html')

if __name__ == '__main__':
    app.run(debug=True)
