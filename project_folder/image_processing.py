from PIL import Image, ImageFilter, ImageDraw, ImageFont
import numpy as np
import os
import glob

os.makedirs('outputs', exist_ok=True)
os.makedirs('images', exist_ok=True)

def main():
    print("Обработка изображений\n")

    image_files = glob.glob('images/*.jpg') + glob.glob('images/*.png') + glob.glob('images/*.jpeg')
    
    if not image_files:
        print("Поместите ваши изображения в папку 'images/'")
        print("Форматы: JPG, PNG, JPEG")
        return

    input_image = image_files[0]
    print(f"Используем изображение: {input_image}\n")

    print("Основные операции:")

    img = Image.open(input_image)
    print(f"Размер оригинала: {img.size}")
    print(f"Формат: {img.format}, Цветовой режим: {img.mode}")

    img.save('outputs/1_original.jpg')
    print("Оригинал сохранен: outputs/1_original.jpg")

    new_size = (img.width // 2, img.height // 2)
    resized = img.resize(new_size)
    resized.save('outputs/2_resized.jpg')
    print("Изменен размер: outputs/2_resized.jpg")

    rotated = img.rotate(45, expand=True)
    rotated.save('outputs/3_rotated.jpg')
    print("Повернуто: outputs/3_rotated.jpg")

    left = img.width * 0.25
    top = img.height * 0.25
    right = img.width * 0.75
    bottom = img.height * 0.75
    cropped = img.crop((left, top, right, bottom))
    cropped.save('outputs/4_cropped.jpg')
    print("Обрезано: outputs/4_cropped.jpg")

    print("\nМанипуляции с цветом:")

    gray = img.convert('L')
    gray.save('outputs/5_grayscale.jpg')
    print("Оттенки серого: outputs/5_grayscale.jpg")

    if img.mode == 'RGB':
        r, g, b = img.split()
        r.save('outputs/6_red_channel.jpg')
        g.save('outputs/6_green_channel.jpg')
        b.save('outputs/6_blue_channel.jpg')
        print("Разделены каналы RGB")

    inverted = Image.eval(img, lambda x: 255 - x)
    inverted.save('outputs/7_inverted.jpg')
    print("Инверсия цветов: outputs/7_inverted.jpg")

    print("\nНаложение фильтров:")

    blurred = img.filter(ImageFilter.BLUR)
    blurred.save('outputs/8_blurred.jpg')
    print("Размытие: outputs/8_blurred.jpg")

    smoothed = img.filter(ImageFilter.SMOOTH)
    smoothed.save('outputs/9_smoothed.jpg')
    print("Сглаживание: outputs/9_smoothed.jpg")

    sharpened = img.filter(ImageFilter.SHARPEN)
    sharpened.save('outputs/10_sharpened.jpg')
    print("Повышение резкости: outputs/10_sharpened.jpg")

    embossed = img.filter(ImageFilter.EMBOSS)
    embossed.save('outputs/11_embossed.jpg')
    print("Тиснение: outputs/11_embossed.jpg")

    print("\nСегментация и наложение:")

    print("Извлечение части (см. outputs/4_cropped.jpg)")

    if len(image_files) >= 2:
        overlay_img = Image.open(image_files[1])
        overlay_img = overlay_img.resize((img.width // 3, img.height // 3))

        composite = img.copy()

        position = (img.width - overlay_img.width, img.height - overlay_img.height)

        if overlay_img.mode == 'RGBA':
            composite.paste(overlay_img, position, overlay_img)
        else:
            composite.paste(overlay_img, position)
        
        composite.save('outputs/12_composite.jpg')
        print("Наложение изображений: outputs/13_composite.jpg")

    watermark = img.copy()
    draw = ImageDraw.Draw(watermark)
    
    try:
        font = ImageFont.truetype("arial.ttf", 40)
    except:
        font = ImageFont.load_default()

    text = "WATERMARK"
    text_position = (watermark.width - 200, watermark.height - 50)

    draw.text(text_position, text, font=font, fill=(255, 255, 255, 128))
    watermark.save('outputs/13_watermark.jpg')
    print("Водяной знак: outputs/13_watermark.jpg")

    print("\nВычисления:")

    img_array = np.array(img)
    print(f"Размер массива: {img_array.shape}")
    print(f"Тип данных: {img_array.dtype}")

    if len(image_files) >= 2:
        img2 = Image.open(image_files[1]).resize(img.size)
        img2_array = np.array(img2)

        if img_array.shape == img2_array.shape:
            difference = np.abs(img_array - img2_array)
            diff_img = Image.fromarray(difference.astype('uint8'))
            diff_img.save('outputs/14_difference.jpg')
            print("Разность изображений: outputs/14_difference.jpg")

    print("\nСоздание анимации:")
    
    frames = []
    for angle in range(0, 360, 30):
        frame = img.rotate(angle, expand=True)
        frame = frame.resize((200, 200))
        frames.append(frame)

    frames[0].save(
        'outputs/16_animation.gif',
        save_all=True,
        append_images=frames[1:],
        duration=100,
        loop=0
    )
    print("Анимация GIF: outputs/15_animation.gif")

    print("Результаты сохранены в папке 'outputs/'")

if __name__ == "__main__":
    main()