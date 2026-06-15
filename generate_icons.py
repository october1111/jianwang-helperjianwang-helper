from PIL import Image, ImageDraw, ImageFont

for size in [192, 512]:
    img = Image.new('RGBA', (size, size), (79, 110, 247, 255))
    draw = ImageDraw.Draw(img)
    
    # Draw circle background for emoji area
    circle_margin = size // 6
    draw.ellipse(
        [circle_margin, circle_margin, size - circle_margin, size - circle_margin * 2],
        fill=(255, 255, 255, 30)
    )
    
    # Try to use a font, fall back to default
    try:
        font_size = size // 3
        font = ImageFont.truetype("seguiemj.ttf", font_size)
        draw.text((size//2, size//2 - font_size//4), "🧠", font=font, fill=(255,255,255,255), anchor="mm")
    except:
        # Draw a brain-like shape with text
        try:
            font = ImageFont.truetype("arial.ttf", size // 3)
            draw.text((size//2, size//2), "B", font=font, fill=(255,255,255,255), anchor="mm")
        except:
            draw.text((size//2, size//2), "🧠", fill=(255,255,255,255), anchor="mm")
    
    # Draw text at bottom
    try:
        font2 = ImageFont.truetype("arial.ttf", size // 8)
        draw.text((size//2, size - size//6), "健忘助手", font=font2, fill=(255,255,255,220), anchor="mm")
    except:
        pass
    
    img.save(f'icons/icon-{size}.png')
    print(f'Generated icons/icon-{size}.png ({size}x{size})')
