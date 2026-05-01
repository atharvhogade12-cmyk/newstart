import pyautogui
import cv2
import numpy as np

# 1. Define the screen size and codec
SCREEN_SIZE = tuple(pyautogui.size())
FOURCC = cv2.VideoWriter_fourcc(*"mp4v") # Codec for MP4
FPS = 12.0 # Frames per second

# 2. Create the VideoWriter object
output_file = "screen_record.mp4"
out = cv2.VideoWriter(output_file, FOURCC, FPS, SCREEN_SIZE)

print("Recording... Press 'q' to stop.")

try:
    while True:
        # Take a screenshot
        img = pyautogui.screenshot()
        
        # Convert the screenshot to a numpy array (OpenCV format)
        frame = np.array(img)
        
        # Convert colors from RGB (PyAutoGUI) to BGR (OpenCV)
        frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
        
        # Write the frame to the video file
        out.write(frame)
        
        # (Optional) Display the recording live
        cv2.imshow("Recording", frame)
        
        # Stop if the user presses 'q'
        if cv2.waitKey(1) == ord("q"):
            break

finally:
    # 3. Clean up
    out.release()
    cv2.destroyAllWindows()
    print(f"Recording saved as: {output_file}")