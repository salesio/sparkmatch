import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

def create_og_banner():
    width = 1200
    height = 630
    
    # Base canvas with deep luxury obsidian & amethyst gradient
    img = Image.new("RGBA", (width, height), (16, 6, 28, 255))
    draw = ImageDraw.Draw(img)
    
    # 1. Background radial gradient
    for y in range(height):
        factor = y / height
        r = int(28 * (1 - factor) + 10 * factor)
        g = int(10 * (1 - factor) + 4 * factor)
        b = int(44 * (1 - factor) + 18 * factor)
        draw.line([(0, y), (width, y)], fill=(r, g, b, 255))
        
    # 2. Atmospheric glowing neon blooms
    # Hot magenta bloom behind logo/title
    glow1 = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    ImageDraw.Draw(glow1).ellipse([(-120, 80), (500, 600)], fill=(255, 60, 110, 55))
    glow1 = glow1.filter(ImageFilter.GaussianBlur(95))
    img = Image.alpha_composite(img, glow1)

    # Electric violet bloom on top right
    glow2 = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    ImageDraw.Draw(glow2).ellipse([(650, -80), (1280, 520)], fill=(138, 43, 226, 65))
    glow2 = glow2.filter(ImageFilter.GaussianBlur(100))
    img = Image.alpha_composite(img, glow2)

    # Coral/Golden spark bloom in center
    glow3 = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    ImageDraw.Draw(glow3).ellipse([(420, 180), (880, 580)], fill=(255, 120, 80, 35))
    glow3 = glow3.filter(ImageFilter.GaussianBlur(85))
    img = Image.alpha_composite(img, glow3)

    # 3. Model Portrait Integration (Clean crop with NO UI overlay text)
    user_img_path = r"C:/Users/Alves King Edition/.gemini/antigravity/brain/69d41023-415b-4559-a0e3-e8afc925bc4f/.user_uploaded/media_1790690335925.png"
    if os.path.exists(user_img_path):
        portrait_src = Image.open(user_img_path).convert("RGBA")
        pw, ph = portrait_src.size
        # Pure face, hair, and shoulders: top 6% to 51% (y: 50 to 425)
        crop_box = (0, int(ph * 0.06), pw, int(ph * 0.52))
        portrait_clean = portrait_src.crop(crop_box)
        
        # Scale to fill right half gracefully
        target_h = height
        aspect = portrait_clean.width / portrait_clean.height
        target_w = int(target_h * aspect)
        portrait_clean = portrait_clean.resize((target_w, target_h), Image.Resampling.LANCZOS)
        
        # Enhance contrast and warmth slightly
        enhancer = ImageEnhance.Contrast(portrait_clean)
        portrait_clean = enhancer.enhance(1.08)

        # Smooth horizontal alpha mask for seamless blend on left & bottom edges
        mask = Image.new("L", (target_w, target_h), 255)
        for x in range(target_w):
            for y in range(target_h):
                if x < int(target_w * 0.42):
                    h_factor = (x / (target_w * 0.42)) ** 1.8
                else:
                    h_factor = 1.0
                
                if y > int(target_h * 0.82):
                    v_factor = ((target_h - y) / (target_h * 0.18)) ** 1.3
                else:
                    v_factor = 1.0
                
                alpha = int(255 * h_factor * v_factor)
                mask.putpixel((x, y), max(0, min(255, alpha)))

        # Paste portrait on right
        pos_x = width - target_w + 30
        img.paste(portrait_clean, (pos_x, 0), mask)

    # 4. Vignette / Contrast Shade for left text readability
    vignette = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    v_draw = ImageDraw.Draw(vignette)
    for x in range(int(width * 0.72)):
        factor = 1.0 - (x / (width * 0.72)) ** 1.4
        alpha = int(230 * factor)
        v_draw.line([(x, 0), (x, height)], fill=(14, 5, 22, alpha))
    img = Image.alpha_composite(img, vignette)

    # 5. Fonts setup
    font_dir = "C:/Windows/Fonts"
    font_heavy = os.path.join(font_dir, "arialbd.ttf")
    font_bold = os.path.join(font_dir, "segoeuib.ttf")
    font_reg = os.path.join(font_dir, "segoeui.ttf")

    f_pill = ImageFont.truetype(font_bold, 13)
    f_title1 = ImageFont.truetype(font_heavy, 50)
    f_title2 = ImageFont.truetype(font_heavy, 50)
    f_desc = ImageFont.truetype(font_reg, 21)
    f_badge = ImageFont.truetype(font_bold, 15)
    f_cta = ImageFont.truetype(font_bold, 18)
    f_url = ImageFont.truetype(font_bold, 17)
    f_footer = ImageFont.truetype(font_reg, 15)

    # 6. Separate UI Layer for transparent pills and badges to ensure proper Alpha Compositing
    ui_layer = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    ui_draw = ImageDraw.Draw(ui_layer)

    # Top Pill: GLOBAL DATING & AUTHENTIC CONNECTIONS
    pill_x = 64
    pill_y = 52
    pill_w = 400
    pill_h = 34
    ui_draw.rounded_rectangle(
        [pill_x, pill_y, pill_x + pill_w, pill_y + pill_h],
        radius=17,
        fill=(255, 75, 110, 45),
        outline=(255, 100, 140, 160),
        width=1
    )
    ui_draw.text((pill_x + 18, pill_y + 8), "GLOBAL DATING & AUTHENTIC CONNECTIONS", fill=(255, 230, 240, 255), font=f_pill)

    # 7. SparkMatch Horizontal Logo
    logo_path = r"assets/images/app_logo_horizontal.png"
    if os.path.exists(logo_path):
        logo = Image.open(logo_path).convert("RGBA")
        lw, lh = logo.size
        target_lw = 340
        target_lh = int(target_lw * (lh / lw))
        logo = logo.resize((target_lw, target_lh), Image.Resampling.LANCZOS)
        img.paste(logo, (60, 106), logo)

    # 8. Main Catchy Headline
    title_y = 206
    ui_draw.text((64, title_y), "Ignite Genuine ", fill=(255, 255, 255, 255), font=f_title1)
    w_first = ui_draw.textlength("Ignite Genuine ", font=f_title1)
    ui_draw.text((64 + int(w_first), title_y), "Sparks", fill=(255, 75, 110, 255), font=f_title2)

    # 9. Clear Descriptive Subtitle
    ui_draw.text((64, 276), "Connect with verified singles worldwide for authentic", fill=(230, 224, 240, 240), font=f_desc)
    ui_draw.text((64, 308), "romance, deep conversations, and memorable moments.", fill=(230, 224, 240, 240), font=f_desc)

    # 10. Feature Badges (3 modern pills with distinct glowing styles)
    badges = [
        ("Verified Profiles", (255, 255, 255, 30), (255, 255, 255, 100)),
        ("Worldwide Passport", (255, 75, 110, 45), (255, 75, 110, 140)),
        ("Instant Match Chat", (138, 43, 226, 50), (138, 43, 226, 150)),
    ]
    
    bx = 64
    by = 368
    for b_text, bg_color, border_color in badges:
        bw = int(ui_draw.textlength(b_text, font=f_badge)) + 32
        ui_draw.rounded_rectangle([bx, by, bx + bw, by + 38], radius=19, fill=bg_color, outline=border_color, width=1)
        ui_draw.text((bx + 16, by + 9), b_text, fill=(255, 255, 255, 255), font=f_badge)
        bx += bw + 14

    # 11. Bottom Action CTA Button
    cta_x = 64
    cta_y = 440
    cta_w = 320
    cta_h = 54
    
    # CTA Gradient button
    for cx in range(cta_w):
        factor = cx / cta_w
        r = int(255 * (1 - factor) + 240 * factor)
        g = int(75 * (1 - factor) + 40 * factor)
        b = int(110 * (1 - factor) + 160 * factor)
        ui_draw.line([(cta_x + cx, cta_y), (cta_x + cx, cta_y + cta_h)], fill=(r, g, b, 255))
        
    cta_mask = Image.new("L", (cta_w, cta_h), 0)
    ImageDraw.Draw(cta_mask).rounded_rectangle([0, 0, cta_w, cta_h], radius=27, fill=255)
    
    # Redraw clean button background with rounded mask
    btn_crop = ui_layer.crop((cta_x, cta_y, cta_x + cta_w, cta_y + cta_h))
    btn_final = Image.new("RGBA", (cta_w, cta_h), (0, 0, 0, 0))
    btn_final.paste(btn_crop, (0, 0), cta_mask)
    
    # Clear the unmasked rectangle on ui_layer and paste masked button
    ui_draw.rectangle([cta_x, cta_y, cta_x + cta_w, cta_y + cta_h], fill=(0, 0, 0, 0))
    ui_layer.paste(btn_final, (cta_x, cta_y), cta_mask)
    
    ui_draw.text((cta_x + 55, cta_y + 15), "Get Started • Join Now", fill=(255, 255, 255, 255), font=f_cta)

    # 12. Bottom URL and Security Trust Badge
    ui_draw.text((64, 532), "damatch-app.web.app", fill=(255, 75, 110, 255), font=f_url)
    ui_draw.text((290, 533), "•   Free Registration   •   100% Private & Verified", fill=(190, 182, 205, 210), font=f_footer)

    # Composite UI Layer over base image
    img = Image.alpha_composite(img, ui_layer)

    # Save to all target locations
    out_paths = [
        "web/og_preview.png",
        "web/assets/images/og_preview.png",
        "assets/images/og_preview.png",
        r"C:\Users\Alves King Edition\.gemini\antigravity\brain\69d41023-415b-4559-a0e3-e8afc925bc4f\og_preview.png"
    ]
    
    rgb_img = img.convert("RGB")
    for p in out_paths:
        rgb_img.save(p, "PNG", optimize=True)
        print(f"Saved: {p} ({os.path.getsize(p)} bytes)")

if __name__ == "__main__":
    create_og_banner()
