from PIL import Image
import os

def reduce_image_size(input_path, output_path, scale_percent, quality_level):
    try:
        # Open the original image
        with Image.open(input_path) as img:
            # Calculate new dimensions
            width, height = img.size
            new_width = int(width * (scale_percent / 100))
            new_height = int(height * (scale_percent / 100))
            
            # Resize the image (keeps the full frame, just smaller)
            # Resampling with LANCZOS helps maintain high quality while shrinking
            resized_img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
            
            # Save with the specified quality (1-95)
            resized_img.save(output_path, "JPEG", optimize=True, quality=quality_level)
            
            # Compare sizes
            original_size = os.path.getsize(input_path) / 1024
            new_size = os.path.getsize(output_path) / 1024
            
            print(f"Success!")
            print(f"Original Size: {original_size:.2f} KB")
            print(f"Reduced Size: {new_size:.2f} KB")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    path = input("Enter the full path to your photo: ")
    save_as = "reduced_photo.jpg"
    
    # User inputs for reduction
    scale = int(input("Enter scale percentage (e.g., 50 for half size): "))
    quality = int(input("Enter quality (1-95, lower means smaller file): "))
    
    reduce_image_size(path, save_as, scale, quality)