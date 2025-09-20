import cv2
from PIL import Image
import os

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
