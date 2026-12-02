# Simple menu for introductory username and password exercises.
import login
import validate_password


def main():
    while True:
        print('\nUSERNAME AND PASSWORD VALIDATION')
        print('1. Generate a login name')
        print('2. Validate a password')
        print('3. Exit')
        choice = input('Choose an option (1-3): ')

        if choice == '1':
            first = input('First name: ')
            last = input('Last name: ')
            idnumber = input('ID number: ')
            print('Generated login name:', login.get_login_name(first, last, idnumber))
        elif choice == '2':
            validate_password.main()
        elif choice == '3':
            print('Goodbye!')
            break
        else:
            print('Please choose 1, 2 or 3.')


if __name__ == '__main__':
    main()
