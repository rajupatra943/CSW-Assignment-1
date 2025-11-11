def validate_password(password):
    errors = []

    # Rule 1: Minimum length
    if len(password) < 8:
        errors.append("Password must be at least 8 characters long.")

    # Rule 2: At least one uppercase letter
    if not any(ch.isupper() for ch in password):
        errors.append("Password must include at least one uppercase letter (A–Z).")

    # Rule 3: At least one lowercase letter
    if not any(ch.islower() for ch in password):
        errors.append("Password must include at least one lowercase letter (a–z).")

    # Rule 4: At least one digit
    if not any(ch.isdigit() for ch in password):
        errors.append("Password must include at least one digit (0–9).")

    # Rule 5: At least one special character
    special_characters = "!@#$%^&*()-_=+[]{};:'\",.<>?/|\\`~"
    if not any(ch in special_characters for ch in password):
        errors.append("Password must include at least one special character (!@#$%^&* etc.).")

    # Rule 6: No spaces allowed
    if " " in password:
        errors.append("Password must not contain spaces.")

    # Final result
    if not errors:
        return True, "Password is valid."
    else:
        return False, "Invalid password:\n" + "\n".join(errors)


# --- Main program ---
password = input("Enter a password: ")
valid, message = validate_password(password)
print(message)