from PIL import Image, ImageDraw
import random, os, numpy as np

# ---------- BASIC GENERATOR ----------

def generate_texture(width, height, pattern="noise", save_path="textures", name="texture", color=(255, 255, 255, 255)):
    os.makedirs(save_path, exist_ok=True)
    img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    pixels = img.load()

    if pattern == "noise":
        for x in range(width):
            for y in range(height):
                gray = random.randint(0, 255)
                alpha = random.randint(100, 255)
                pixels[x, y] = (gray, gray, gray, alpha)

    elif pattern == "checkered":
        tile_size = 32

        print("\n🎨 Checker Pattern Color Options")
        print("1. Random colors")
        print("2. Custom RGBA colors")
        color_choice = input("Choose option (1 or 2): ").strip()

        if color_choice == "2":
            try:
                print("Enter RGBA for Color 1 (e.g. 255 0 0 255):")
                r1, g1, b1, a1 = map(int, input("> ").split())
                print("Enter RGBA for Color 2 (e.g. 0 0 255 255):")
                r2, g2, b2, a2 = map(int, input("> ").split())
                color1 = (r1, g1, b1, a1)
                color2 = (r2, g2, b2, a2)
            except:
                print("⚠️ Invalid input, using random colors instead.")
                color1 = (
                    random.randint(0, 255),
                    random.randint(0, 255),
                    random.randint(0, 255),
                    255
                )
                color2 = (
                    random.randint(0, 255),
                    random.randint(0, 255),
                    random.randint(0, 255),
                    255
                )
        else:
            color1 = (
                random.randint(0, 255),
                random.randint(0, 255),
                random.randint(0, 255),
                255
            )
            color2 = (
                random.randint(0, 255),
                random.randint(0, 255),
                random.randint(0, 255),
                255
            )

        for ty in range(0, height, tile_size):
            for tx in range(0, width, tile_size):
                use_first = ((tx // tile_size) + (ty // tile_size)) % 2 == 0
                fill_color = color1 if use_first else color2
                for x in range(tx, min(tx + tile_size, width)):
                    for y in range(ty, min(ty + tile_size, height)):
                        pixels[x, y] = fill_color



    elif pattern == "gradient":
        for x in range(width):
            for y in range(height):
                r = int(255 * (x / width))
                g = int(255 * (y / height))
                b = 128
                a = 255
                pixels[x, y] = (r, g, b, a)

    elif pattern == "dots":
        img.paste((240, 240, 240, 0), [0, 0, width, height])
        
        # Scale number of dots based on image area
        num_dots = (width * height) // 100  # Adjust divisor to control density
        
        for _ in range(num_dots):
            x = random.randint(0, width)
            y = random.randint(0, height)
            size = random.randint(2, 6)
            color = (
                random.randint(0, 255),
                random.randint(0, 255),
                random.randint(0, 255),
                random.randint(100, 255)
            )
            draw.ellipse((x, y, x + size, y + size), fill=color)

    elif pattern == "solid":
        img.paste(color, [0, 0, width, height])

    elif pattern == "plus":
        thickness = width // 3
        cx, cy = width // 2, height // 2
        draw.rectangle([(cx - thickness // 2, 0), (cx + thickness // 2, height)], fill=color)
        draw.rectangle([(0, cy - thickness // 2), (width, cy + thickness // 2)], fill=color)

    elif pattern == "grid3x3":
        spacing = width // 12
        square_size = (width - spacing * 4) // 3
        for row in range(3):
            for col in range(3):
                x = spacing + col * (square_size + spacing)
                y = spacing + row * (square_size + spacing)
                draw.rectangle([(x, y), (x + square_size, y + square_size)], fill=color)

    elif pattern == "3d_texture":
        print("🧱 Generating 3D-style texture (heightmap + color + normal)...")
        heightmap = generate_heightmap(width, height, save_path)
        colorize_heightmap(os.path.join(save_path, "heightmap.png"),
                           os.path.join(save_path, "color_texture.png"))
        height_to_normal(os.path.join(save_path, "heightmap.png"),
                         os.path.join(save_path, "normal_map.png"))
        print("✅ All 3D textures saved!")

    else:
        raise ValueError(f"Unknown pattern: {pattern}")

    if pattern != "3d_texture":
        file_path = os.path.join(save_path, f"{name}_{pattern}.png")
        img.save(file_path, "PNG")
        print(f"✅ Saved: {file_path}")


# ---------- HEIGHTMAP GENERATION ----------

def generate_heightmap(width, height, save_path="textures", name="heightmap.png"):
    def smoothstep(t):
        return t * t * (3 - 2 * t)

    def interpolate(a, b, t):
        return a + (b - a) * smoothstep(t)

    grid_size = 32
    grid = np.random.rand(height // grid_size + 2, width // grid_size + 2)
    img = Image.new("L", (width, height))
    pixels = img.load()

    for y in range(height):
        for x in range(width):
            gx, gy = x / grid_size, y / grid_size
            x0, y0 = int(gx), int(gy)
            dx, dy = gx - x0, gy - y0

            v00 = grid[y0, x0]
            v10 = grid[y0, x0 + 1]
            v01 = grid[y0 + 1, x0]
            v11 = grid[y0 + 1, x0 + 1]

            i1 = interpolate(v00, v10, dx)
            i2 = interpolate(v01, v11, dx)
            value = interpolate(i1, i2, dy)
            pixels[x, y] = int(value * 255)

    path = os.path.join(save_path, name)
    img.save(path)
    print(f"✅ Heightmap saved: {path}")
    return img


# ---------- COLORIZE HEIGHTMAP ----------

def colorize_heightmap(heightmap_path, output_path="colored_texture.png"):
    heightmap = Image.open(heightmap_path).convert("L")
    width, height = heightmap.size
    img = Image.new("RGBA", (width, height))

    def lerp(a, b, t):
        return int(a + (b - a) * t)

    def blend(c1, c2, t):
        return tuple(lerp(c1[i], c2[i], t) for i in range(3)) + (255,)

    for x in range(width):
        for y in range(height):
            h = heightmap.getpixel((x, y))

            if h < 80:
                color = (100, 70, 40, 255)  # dirt
            elif h < 160:
                t = (h - 80) / 80
                color = blend((100, 70, 40), (34, 139, 34), t)  # dirt -> grass
            elif h < 210:
                t = (h - 160) / 50
                color = blend((34, 139, 34), (180, 180, 150), t)  # grass -> rock
            else:
                t = (h - 210) / 45
                color = blend((180, 180, 150), (255, 255, 255), t)  # rock -> snow

            img.putpixel((x, y), color)

    img.save(output_path)
    print(f"✅ Colored texture saved: {output_path}")
    return img


# ---------- NORMAL MAP GENERATION ----------

def height_to_normal(heightmap_path, output_path="normal_map.png", strength=1.0):
    height = Image.open(heightmap_path).convert("L")
    w, h = height.size
    height_data = np.asarray(height, dtype=np.float32) / 255.0
    normal_map = np.zeros((h, w, 3), dtype=np.uint8)

    for y in range(1, h - 1):
        for x in range(1, w - 1):
            dx = (height_data[y, x + 1] - height_data[y, x - 1]) * strength
            dy = (height_data[y + 1, x] - height_data[y - 1, x]) * strength

            nx, ny, nz = -dx, -dy, 1.0
            length = (nx ** 2 + ny ** 2 + nz ** 2) ** 0.5
            nx, ny, nz = nx / length, ny / length, nz / length

            r = int((nx * 0.5 + 0.5) * 255)
            g = int((ny * 0.5 + 0.5) * 255)
            b = int((nz * 0.5 + 0.5) * 255)
            normal_map[y, x] = (r, g, b)

    img = Image.fromarray(normal_map, "RGB")
    img.save(output_path)
    print(f"✅ Normal map saved: {output_path}")
    return img
