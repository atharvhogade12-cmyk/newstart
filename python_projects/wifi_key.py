import subprocess
import os
def get_wifi_passwords():
    # Get Wi-Fi profiles
    profiles_data = subprocess.check_output(['netsh', 'wlan', 'show', 'profiles']).decode('utf-8').split('\n')
    profiles = [i.split(":")[1].strip() for i in profiles_data if "All User Profile" in i]

    # Get passwords for each profile
    for profile in profiles:
        try:
            details = subprocess.check_output(['netsh', 'wlan', 'show', 'profile', profile, 'key=clear']).decode('utf-8').split('\n')
            password = [i.split(":")[1].strip() for i in details if "Key Content" in i]
            print(f"SSID: {profile}")
            print(f"Password: {password[0] if password else 'Not found'}")
            print("-" * 50)
        except Exception as e:
            print(f"Error retrieving password for {profile}: {e}")

if __name__ == "__main__":
    get_wifi_passwords()
    os.system('pause')