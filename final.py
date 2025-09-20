from PIL import Image, ImageDraw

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
