from rembg import remove
from PIL import Image
import io
import cv2
import os
from PIL import Image, ImageDraw

# Read input image
input_path = "input.jpg"       # Make sure this file exists
output_path = "output.png"     # Transparent background
final_path = "output_white_bg.jpg"  # With white background

try:
    with open(input_path, "rb") as f:
        input_data = f.read()

    # Remove background
    output_data = remove(input_data)

    # Save transparent image
    with open(output_path, "wb") as f:
        f.write(output_data)

    # Convert to white background
    image = Image.open(io.BytesIO(output_data)).convert("RGBA")
    white_bg = Image.new("RGBA", image.size, (255, 255, 255, 255))
    result = Image.alpha_composite(white_bg, image).convert("RGB")
    result.save(final_path)

    print("✅ Done! Image saved as", final_path)

except Exception as e:
    print("❌ Error:", e)
# Load image
image_path = "output_white_bg.jpg"  # Ensure this file exists
output_path = "final_id_photo.jpg"

# Check if image exists
if not os.path.exists(image_path):
    print("❌ File not found:", image_path)
    exit()

# Read image and convert to grayscale
img = cv2.imread(image_path)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Load face detector
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

if len(faces) == 0:
    print("❌ No face detected.")
    exit()

# Use first detected face
(x, y, w, h) = faces[0]

# Padding for head and shoulders
pad_w = int(w * 1.2)
pad_h = int(h * 1.6)

center_x = x + w // 2
center_y = y + h // 2

new_x = max(center_x - pad_w // 2, 0)
new_y = max(center_y - pad_h // 2, 0)
new_w = min(pad_w, img.shape[1] - new_x)
new_h = min(pad_h, img.shape[0] - new_y)

# Crop and convert to PIL
cropped = img[new_y:new_y + new_h, new_x:new_x + new_w]
cropped_pil = Image.fromarray(cv2.cvtColor(cropped, cv2.COLOR_BGR2RGB))

# Resize to 3.5 cm x 4.5 cm @ 300 DPI = 413 x 531 pixels
final_img = cropped_pil.resize((413, 531), Image.LANCZOS)

# Save with 300 DPI
final_img.save(output_path, dpi=(300, 300))
print("✅ Saved:", output_path)
print("📏 Size: 3.5 cm × 4.5 cm (413 × 531 px @ 300 DPI)")

# Constants
photo_path = "final_id_photo.jpg"  # Your 35×45 mm photo
output_sheet = "sheet_6x4_with_crop_lines.jpg"

# Sizes in pixels at 300 DPI
sheet_width, sheet_height = 1800, 1200  # 6×4 inch at 300 DPI
photo_w, photo_h = 413, 531             # 3.5×4.5 cm at 300 DPI
padding = 30                            # space between photos

# Load the photo
photo = Image.open(photo_path)

# Create blank white canvas
sheet = Image.new("RGB", (sheet_width, sheet_height), "white")
draw = ImageDraw.Draw(sheet)

# Compute grid placement (2 rows × 4 columns = 8 photos)
cols = 4
rows = 2
start_x = (sheet_width - (cols * photo_w + (cols - 1) * padding)) // 2
start_y = (sheet_height - (rows * photo_h + (rows - 1) * padding)) // 2

# Paste photos and draw crop lines
for row in range(rows):
    for col in range(cols):
        x = start_x + col * (photo_w + padding)
        y = start_y + row * (photo_h + padding)

        # Paste photo
        sheet.paste(photo, (x, y))

        # Draw crop rectangle
        draw.rectangle([x, y, x + photo_w, y + photo_h], outline="black", width=2)

# Save the output
sheet.save(output_sheet, dpi=(300, 300))
print("✅ Saved:", output_sheet)
print("🖨️ Ready to print on 6×4 inch paper with crop lines.")

