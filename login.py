# Generate a login name and validate passwords.

def get_login_name(first, last, idnumber):
    """Use the first three characters of each name and last three of the ID."""
    return first[:3] + last[:3] + idnumber[-3:]


def valid_password(password):
    """Require at least seven characters, uppercase, lowercase and a digit."""
    if len(password) < 7:
        return False

    has_uppercase = False
    has_lowercase = False
    has_digit = False

    for ch in password:
        if ch.isupper():
            has_uppercase = True
        if ch.islower():
            has_lowercase = True
        if ch.isdigit():
            has_digit = True

    return has_uppercase and has_lowercase and has_digit
