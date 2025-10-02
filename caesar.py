def caesar(text, shift, mode):
    result = ""
    if mode == 'decrypt':
        shift = -shift
    for char in text:
        if char.isalpha():  # Check if the character is a letter
            start = ord('a') if char.islower() else ord('A')
            shifted_char_code = (ord(char) - start + shift) % 26 + start
            result += chr(shifted_char_code)
        else:
            result += char       
    return result
if __name__ == "__main__":
    print("--- Caesar Cipher Program ---")
    while True:
        choice = input("Do you want to (e)ncrypt or (d)ecrypt the message? (or 'q' to quit): ").lower()
        if choice == 'q':
            print("Goodbye!")
            break
        if choice not in ['e', 'd']:
            print("Invalid choice. Please enter 'e' or 'd'.")
            continue
        message = input("Enter your message: ")
        while True:
            try:
                key = int(input("Enter the shift value (a number): "))
                break
            except ValueError:
                print("Invalid input. Please enter a whole number for the shift value.")
        if choice == 'e':
            encrypted_message = caesar(text=message, shift=key, mode='encrypt')
            print("\n--- Encrypted Message ---")
            print(encrypted_message)
            print("-" * 25 + "\n")
        else: # choice == 'd'
            decrypted_message = caesar(text=message, shift=key, mode='decrypt')
            print("\n--- Decrypted Message ---")
            print(decrypted_message)
            print("-" * 25 + "\n")
