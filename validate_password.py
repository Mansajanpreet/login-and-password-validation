# Ask for a password until it meets the validation rules.
import login


def main():
    password = input('Enter a password to validate: ')
    while not login.valid_password(password):
        print('That password is not valid. Use at least 7 characters, an uppercase letter, a lowercase letter, and a digit.')
        password = input('Enter a password to validate: ')
    print('That is a valid password.')


if __name__ == '__main__':
    main()
