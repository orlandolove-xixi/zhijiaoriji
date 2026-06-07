from PIL import Image
import os

def compress_image(input_path, max_width=800):
    try:
        with Image.open(input_path) as img:
            width, height = img.size
            if width > max_width:
                ratio = max_width / width
                new_height = int(height * ratio)
                img = img.resize((max_width, new_height), Image.Resampling.LANCZOS)
            
            original_size = os.path.getsize(input_path)
            img.save(input_path, quality=85, optimize=True)
            new_size = os.path.getsize(input_path)
            print(f"Compressed {input_path}: {original_size/1024:.2f}KB -> {new_size/1024:.2f}KB")
            return True
    except Exception as e:
        print(f"Error compressing {input_path}: {e}")
        return False

if __name__ == "__main__":
    large_images = [
        'ai-art.jpg',
        'companion1.jpg', 
        'companion2.jpg',
        'companion3.jpg',
        'companion4.jpg'
    ]
    
    for img in large_images:
        if os.path.exists(img):
            compress_image(img)
        else:
            print(f"File not found: {img}")
