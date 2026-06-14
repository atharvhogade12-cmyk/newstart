import time
from plyer import notification

print("--- HYDRATION NOTIFIER IS RUNNING ---")
print("I will remind you to drink water every hour.")

# 3600 seconds = 1 hour
# For testing, you can change this to 10 so it alerts every 10 seconds
reminder_interval = 10
#projects
while True:
    # Trigger the Windows notification
    notification.notify(
        title = "Time to Drink Water! 💧",
        message = "You've been working hard. Take a break and hydrate!",
        app_name = "Hydration Bot",
        timeout = 10 # How many seconds the alert stays on screen
    )
    
    # This tells Python to "sleep" and do nothing for the interval
    # This prevents the script from using 100% of your CPU
    time.sleep(reminder_interval)
