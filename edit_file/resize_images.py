from PIL import Image
import os

input_folder = r'C:\Users\wikis\OneDrive\Documents\CCIYR2\Art & AI\stablediffusion\assests\raw'
output_folder = r'C:\Users\wikis\OneDrive\Documents\CCIYR2\Art & AI\stablediffusion\assests\resized'

os.makedirs(output_folder, exist_ok=True)

for filename in os.listdir(input_folder):
    if filename.endswith('.png') or filename.endswith('.jpg'):
        img = Image.open(os.path.join(input_folder, filename))
        img = img.resize((1024, 1024))
        output_path = os.path.join(output_folder, filename)
        img.save(output_path)
        print(f'Resized: {filename}')

print('All images resized successfully!')


