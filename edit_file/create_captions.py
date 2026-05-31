import os

image_folder = r'C:\Users\wikis\OneDrive\Documents\CCIYR2\Art & AI\stablediffusion\assests\resized'
caption_folder = r'C:\Users\wikis\OneDrive\Documents\CCIYR2\Art & AI\stablediffusion\assests\captions'

caption = "wikisfungi style, hand drawn pen and ink illustration, crosshatching, stippling, swirling lines, straight line shading, varied line weight, fine detail, organic fungal form, biological illustration, white paper background, original artwork"

os.makedirs(caption_folder, exist_ok=True)

for filename in os.listdir(image_folder):
    if filename.endswith('.png') or filename.endswith('.jpg'):
        caption_filename = filename.replace('.png', '.txt').replace('.jpg', '.txt')
        caption_path = os.path.join(caption_folder, caption_filename)
        with open(caption_path, 'w') as f:
            f.write(caption)
        print(f'Created caption for: {filename}')

print('All captions created!')