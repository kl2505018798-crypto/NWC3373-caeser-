import time
import string
import random


# --- Your Encryption Function ---
def encrypt_caesar(plaintext, key):
    """
    Encrypts the plaintext using a Caesar cipher with the given key.
    """
    ciphertext = ""
    for char in plaintext:
        if char.isupper():
            shifted_char = chr((ord(char) - 65 + key) % 26 + 65)
            ciphertext += shifted_char
        elif char.islower():
            shifted_char = chr((ord(char) - 97 + key) % 26 + 97)
            ciphertext += shifted_char
        else:
            ciphertext += char

    return ciphertext


# --- Performance Testing Functions ---
def generate_dummy_text(size_in_bytes):
    """
    Generates a random string of exactly the requested byte size
    using standard English letters, numbers, and punctuation.
    """
    chars = string.ascii_letters + string.digits + " ,."
    # random.choices picks 'k' random characters from our list
    return ''.join(random.choices(chars, k=size_in_bytes))


def run_performance_test():
    """
    Tests the encryption time for 1 KB, 100 KB, and 1 MB files.
    """
    # Define exact byte sizes (1 KB = 1024 bytes)
    sizes = {
        "1 KB": 1024,
        "100 KB": 100 * 1024,  # 102,400 bytes
        "1 MB": 1024 * 1024  # 1,048,576 bytes
    }

    key = 7  # Arbitrary key for testing

    print("--- Performance Testing: Substitution Cipher (Caesar) ---")
    print(f"{'File Size':<12} | {'Encryption Time (Seconds)'}")
    print("-" * 45)

    for size_name, size_bytes in sizes.items():
        # 1. Generate the dummy data for the required file size
        test_data = generate_dummy_text(size_bytes)

        # 2. Start the high-precision timer
        start_time = time.perf_counter()

        # 3. Perform the encryption using your function
        encrypt_caesar(test_data, key)

        # 4. Stop the timer
        end_time = time.perf_counter()

        # 5. Calculate and print the duration
        duration = end_time - start_time
        print(f"{size_name:<12} | {duration:.6f} seconds")


if __name__ == "__main__":
    run_performance_test()