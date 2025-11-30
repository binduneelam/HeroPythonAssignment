import re



password=input("enter the password")

print ("passward is",password)



def check_password_strength(password):

    if len(password) < 8 :
        return False
    
    if not (bool(re.search(r"[A-Z]", password)) and bool(re.search(r"[a-z]", password))) :
        return False    
    
    
    if not re.search(r"[0-9]", password):
        return False

    
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False
    
    return  True  


if check_password_strength(password):
        print("✔ Strong password! Security requirements met.")
else:
        print("✘ Weak password! It must contain:")
        print("- At least 8 characters")
        print("- Uppercase and lowercase letters")
        print("- At least one digit (0-9)")
        print("- At least one special character (!, @, #, $, %, etc.)")

