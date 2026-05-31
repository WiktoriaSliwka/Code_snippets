from PIL import Image
import os
from pillow_heif import register_heif_opener
register_heif_opener()

input_folder = r'C:\Users\wikis\OneDrive\Pictures\discordd'
output_folder = r'C:\Users\wikis\OneDrive\Pictures\filechange'

os.makedirs(output_folder, exist_ok=True)

for filename in os.listdir(input_folder):
    if filename.endswith('.png') or filename.endswith('.HEIC'):
        input_path = os.path.join(input_folder, filename)
        new_filename = os.path.splitext(filename)[0] + '.jpeg'  # Fix 1
        output_path = os.path.join(output_folder, new_filename) # Fix 2

        img = Image.open(input_path)

        if img.mode in ('RGBA', 'P', 'LA'):  # Fix 3
            img = img.convert('RGB')

        img.save(output_path, 'JPEG')
        print(f'File converted: {filename} -> {new_filename}')