from rembg import remove
from PIL import Image
import io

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
