def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isupper():
            result += chr((ord(char) - 65 + shift) % 26 + 65)
        elif char.islower():
            result += chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            result += char  # leave spaces, numbers, punctuation unchanged
    return result


def decrypt(text, shift):
    return encrypt(text, -shift)


def main():
    print("===== Caesar Cipher Program =====")
    choice = input("Do you want to (E)ncrypt or (D)ecrypt? ").strip().lower()

    message = input("Enter your message: ")
    shift = int(input("Enter shift value: "))

    if choice == "e":
        result = encrypt(message, shift)
        print("Encrypted message:", result)
    elif choice == "d":
        result = decrypt(message, shift)
        print("Decrypted message:", result)
    else:
        print("Invalid choice. Please enter 'E' or 'D'.")


if __name__ == "__main__":
    main()
