def encrypt_caesar(plaintext, key):
    """
    Encrypts the plaintext using a Caesar cipher with the given key.
    """
    ciphertext = ""

    # Iterate through each character in the plaintext
    for char in plaintext:
        # Check if the character is an uppercase letter
        if char.isupper():
            # Find the position (0-25), apply the shift (key), wrap around using modulo 26,
            # and convert back to ASCII
            shifted_char = chr((ord(char) - 65 + key) % 26 + 65)
            ciphertext += shifted_char
        # Check if the character is a lowercase letter
        elif char.islower():
            # Same logic, but starting at ASCII 97 ('a')
            shifted_char = chr((ord(char) - 97 + key) % 26 + 97)
            ciphertext += shifted_char
        # If it's a number, space, or punctuation, leave it unchanged
        else:
            ciphertext += char

    return ciphertext


def decrypt_caesar(ciphertext, key):
    """
    Decrypts the ciphertext by reversing the Caesar cipher shift.
    """
    # Decryption is simply encryption with a negative key
    return encrypt_caesar(ciphertext, -key)


def main():
    print("--- Substitution Cipher (Caesar) ---")

    # 1. Accept plaintext input from the user
    original_text = input("Enter the plaintext message: ")

    # 2. Allow user-defined key
    while True:
        try:
            key = int(input("Enter the shift key (an integer): "))
            break
        except ValueError:
            print("Invalid input. Please enter a valid integer for the key.")

    # 3. Perform correct encryption
    encrypted_message = encrypt_caesar(original_text, key)
    print("\n[+] Encrypted Message:", encrypted_message)

    # 4. Perform correct decryption
    decrypted_message = decrypt_caesar(encrypted_message, key)
    print("[+] Decrypted Message:", decrypted_message)


if __name__ == "__main__":
    main()