from PIL import Image
import os

def compress_image(input_path, max_width=600, quality=70):
    try:
        with Image.open(input_path) as img:
            width, height = img.size
            if width > max_width:
                ratio = max_width / width
                new_height = int(height * ratio)
                img = img.resize((max_width, new_height), Image.Resampling.LANCZOS)
            
            original_size = os.path.getsize(input_path)
            
            if input_path.lower().endswith('.png'):
                img.save(input_path, optimize=True, quality=quality)
            else:
                img.save(input_path, quality=quality, optimize=True)
            
            new_size = os.path.getsize(input_path)
            saved = (original_size - new_size) / original_size * 100
            print(f"Compressed {input_path}: {original_size/1024:.2f}KB -> {new_size/1024:.2f}KB ({saved:.1f}% saved)")
            return True
    except Exception as e:
        print(f"Error compressing {input_path}: {e}")
        return False

if __name__ == "__main__":
    images_to_compress = [
        # 陪伴板块所有图片
        'companion1.jpg', 
        'companion2.jpg',
        'companion3.jpg',
        'companion4.jpg',
        'companion5.png',
        'companion6.png',
        'companion7.png',
        # 领悟板块第二行右边的图片
        'yi-song.png'
    ]
    
    for img in images_to_compress:
        if os.path.exists(img):
            compress_image(img, max_width=600, quality=60)
        else:
            print(f"File not found: {img}")
