import requests

# 1. Ask for the website URL
# Tip: Beginners should always include 'https://'
url = input("Enter website (e.g., https://google.com): ")

print(f"Checking {url}...")

# 2. Use a try/except block to catch connection errors
try:
    # We use a 10-second timeout so the program doesn't hang forever
    response = requests.get(url, timeout=10)

    # 03 Check the status code
    if response.status_code == 200:
        print("Success! The website is UP.")
    else:
        print(f"The website might be having issues. Status Code: {response.status_code}")

except requests.exceptions.ConnectionError:
    print("Failed to connect! The website is likely DOWN or the URL is wrong.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
