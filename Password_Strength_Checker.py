import re
from Calculate_Entropy import calculate_entropy

Common_passwords: set[str] = {
    "qwerty", "123456", "abcdefg", "00000000", "0000", "abcd", "123456", "password"
}

def password_strength_checker(password: str) -> tuple[str, list[str]]:
    """
    Evaluates password strength and provides improvement suggestions.

    :param password: The password to evaluate.
    :return: A tuple containing the strength rating (str) and a list of improvement suggestions.
    """

    strength: str = "Weak"
    suggestion: list[str] = []

    #Check if the password is in the common list
    if password in Common_passwords:
        return "Very Weak", ["Avoid using common passwords."]

    entropy: float = calculate_entropy(password)

    if len(password) < 8:
        suggestion.append("Use atleast 8 characters")
    if len(password) < 12:
        suggestion.append("Consider using 12+ for better security")

    #suggestions
    if not re.search(r"[a-z]", password):
        suggestion.append("Add lower case letters.")
    if not re.search(r"[A-Z]", password):
        suggestion.append("Add upper case letters.")
    if not re.search(r"[0-9]", password):
        suggestion.append("Add numbers.")
    if not re.search(r"[!@#$%^&*(_)+]", password):
        suggestion.append("Add special characters (!@#$%^&*()_+).")

    #Determine the password strength with the value of entropy
    if entropy > 60:
        strength = "Very Strong"
    elif entropy >50:
        strength = "Strong"
    elif entropy > 40:
        strength = "Good"
    elif entropy > 28:
        strength = "Weak"

    return strength, suggestion

if __name__ == '__main__':
    password_strength_checker()