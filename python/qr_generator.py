import qrcode

print("--- EASY QR CODE MAKER ---")

# 1. Ask the user what they want to turn into a QR code
# This could be a website like ://google.com or just a secret message
data = input("Paste your link or text here: ")

# 2. Use the library to make the QR code "image"
# Beginners usually use the default settings
img = qrcode.make(data)

# 3. Save the image to your computer
# We give it a simple name like 'myqr.png'
name = input("What should we name the file? (example: my_code): ")
img.save(name + ".png")

print("Success! Your QR code is saved as " + name + ".png")
