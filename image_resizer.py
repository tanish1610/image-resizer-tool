import os
from PIL import Image

# --------- Configuration ---------
input_folder = "images_input"   # Folder containing original images
output_folder = "images_output" # Folder to save resized images
new_size = (800, 600)           # Width, Height in pixels
output_format = "JPEG"          # e.g., "JPEG", "PNG", "WEBP"
quality = 85                    # JPEG/WEBP quality (1–100)
# ---------------------------------

# Create output folder if it doesn't exist
os.makedirs(output_folder, exist_ok=True)

# Loop through all files in input folder
for filename in os.listdir(input_folder):
    if filename.lower().endswith((".jpg", ".jpeg", ".png", ".webp", ".bmp", ".gif")):
        img_path = os.path.join(input_folder, filename)
        try:
            with Image.open(img_path) as img:
                # Resize while ignoring aspect ratio (optional: use thumbnail for aspect ratio)
                resized_img = img.resize(new_size)

                # Build new filename with desired extension
                base_name = os.path.splitext(filename)[0]
                output_path = os.path.join(output_folder, f"{base_name}.{output_format.lower()}")

                # Save resized image
                resized_img.save(output_path, output_format, quality=quality)
                print(f"✅ Saved: {output_path}")

        except Exception as e:
            print(f"❌ Error processing {filename}: {e}")

print("🎯 Batch resizing complete!")
