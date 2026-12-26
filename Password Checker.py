import random
import string

class PasswordChecker:
    def __init__(self):
        self.special="!@#$%^&*"
    def check_password(self,password):
        errors=[]
        if not any(c.islower() for c in password):
            errors.append("Password must have a lowercase letter.")
        if not any(c.isupper() for c in password):
            errors.append("Password must have an uppercase letter.")
        if not any(c.isdigit() for c in password):
            errors.append("Password must have a number.")
        if not any(c in self.special for c in password):
            errors.append("Password must have a special character.")
        if len(password)<8:
            errors.append("Password must have at least 8 characters.")
        return errors
    def generate_password(self):
        characters=[random.choice(string.ascii_lowercase),random.choice(string.ascii_uppercase),random.choice(string.digits),random.choice(self.special)]
        all_characters=(string.ascii_letters+string.digits+self.special)
        for i in range(8):
            characters.append(random.choice(all_characters))
        random.shuffle(characters)
        return "".join(characters)
    def run(self):
        password=input("Enter your password: ")
        errors=self.check_password(password)
        if len(errors)==0:
            print("\nStrong Password!")
        else:
            print("\nWeak Password!")
            print("\nProblems:")
            for error in errors:
                print("-",error)
            print("\nSuggested Password:")
            print(self.generate_password())
checker=PasswordChecker()
checker.run()