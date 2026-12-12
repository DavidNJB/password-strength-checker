import pyfiglet
from Password_Strength_Checker import password_strength_checker


def main() -> None:
    password = input("Enter Password: ")
    strength, suggestions = password_strength_checker(password)

    #Results
    print(f"\nPassword Strength: {strength}")
    if suggestions:
        print("Suggestions to improve:")
        for suggestions in suggestions:
            print(f"- {suggestions}")

if __name__ == '__main__':
    ascii_banner = pyfiglet.figlet_format("Password Strength Checker")
    print(ascii_banner + "\n")
    main()

