def text_to_binary(text):
    # Convert each character to an 8-bit binary string
    return " ".join(bin(ord(c)).replace("0b", "").zfill(8) for c in text)

def binary_to_text(binary):
    # Remove spaces and ensure length is valid
    binary = binary.replace(" ", "")
    if len(binary) % 8 != 0:
        return "Invalid binary length! Must be a multiple of 8 bits."
    
    # Split into 8-bit chunks, convert to int, then to char
    chars = [chr(int(binary[i:i+8], 2)) for i in range(0, len(binary), 8)]
    return "".join(chars)

def main():
    print("--- 🔄 Bi-Directional Binary Tool 🔄 ---")
    print("1. Text to Binary (Encode)")
    print("2. Binary to Text (Decode)")
    
    choice = input("\nSelect an option (1 or 2): ")
    
    if choice == '1':
        data = input("Enter text: ")
        print(f"Result: {text_to_binary(data)}")
    elif choice == '2':
        data = input("Enter binary: ")
        print(f"Result: {binary_to_text(data)}")
    else:
        print("Invalid selection.")

if __name__ == "__main__":
    main()