import os
from PIL import Image

INPUT_FOLDER = "tra"
OUTPUT_FOLDER = "gotovie"

COLS = 7
ROWS = 3

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

def split_image(image_path, output_folder):
    img = Image.open(image_path)
    width, height = img.size

    tile_width = width // COLS
    tile_height = height // ROWS

    base_name = os.path.splitext(os.path.basename(image_path))[0]

    count = 0
    for row in range(ROWS):
        for col in range(COLS):
            left = col * tile_width
            upper = row * tile_height
            right = left + tile_width
            lower = upper + tile_height

            crop = img.crop((left, upper, right, lower))

            output_path = os.path.join(
                output_folder,
                f"{base_name}_{row}_{col}.png"
            )

            crop.save(output_path)
            count += 1

    print(f"{image_path} → {count} portraits")

def process_folder():
    for filename in os.listdir(INPUT_FOLDER):
        if filename.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
            path = os.path.join(INPUT_FOLDER, filename)
            split_image(path, OUTPUT_FOLDER)

if __name__ == "__main__":
    process_folder()