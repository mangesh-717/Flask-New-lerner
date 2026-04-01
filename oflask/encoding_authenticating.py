import bcrypt
# class enco_deco:
def hash_password(password):
    salt=bcrypt.gensalt()
    return bcrypt.hashpw(password.encode('utf-8'),salt)
    
    
    
def verifying_pass(plain_password,hashed_password,):
    return bcrypt.checkpw(plain_password.decode('utf-8'),hashed_password)

print(verifying_pass(b'$2b$12$.HR228tNYFY0K8fvUdZtQOtdREPgeVDrBNhALKBxfWXVIB3Toyvr2','Sathe@717'.encode('utf-8')))
# print(hash_password('Sathe@717'))