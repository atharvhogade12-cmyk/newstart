import time
import sys
#clock
try:
    while True:
        current_time = time.strftime('%H:%M:%S %p')
        sys.stdout.write(f"\rCurrent Time: {current_time}")
        sys.stdout.flush()
        time.sleep(1)
except KeyboardInterrupt:
    print("\nClock stopped.")