import math

"""
Calculate password entropy to measure strength.

Entropy formula: entropy = length * log2(charset_size)
- Higher entropy means stronger passwords.
- Charset size depends on included character types (lowercase, uppercase, numbers, symbols).
- Entropy: predicts how long it will take to crack a password if 
sustained attempts to hack it are carried out consistently over a period of time
"""

def calculate_entropy(password: str) -> float:
    charset_size = 0

    #Determine the variety of inputs of the password
    if any(c.lower() for c in password): #for lower characters
        charset_size += 26
    if any(c.upper() for c in password): #for upper characters
        charset_size += 26
    if any(c.isdigit() for c in password):# for digits
        charset_size += 10
    if any(c in "!@#$%^&*()-_+={}[]|;:'\",.<>?/" for c in password):
        charset_size += 32

    if charset_size == 0:
        return 0 #No valid characters, Weak password

    #calculate the entropy
    entropy = len(password) * math.log2(charset_size)
    return entropy

if __name__ == '__main__':
    calculate_entropy()