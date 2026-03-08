from pyscript import display, document


def verify_username():

    username = document.getElementById("username").value

    if len(username) < 7:
        return ["Username must contain at least 7 characters."]
    
    return []


def verify_password():

    password = document.getElementById("password").value
    errors = []

    if len(password) < 10:
        errors.append("Password must be at least 10 characters long.")

    if not any(char.isalpha() for char in password):
        errors.append("Password must contain at least one letter.")

    if not any(char.isdigit() for char in password):
        errors.append("Password must contain at least one number.")

    return errors


def create_account(e):

    document.getElementById("message").innerHTML = ""

    username_errors = verify_username()
    password_errors = verify_password()

    all_errors = username_errors + password_errors

    if len(all_errors) > 0:
        for error in all_errors:
            display(error, target="message")
    else:
        display("Account successfully created!", target="message")