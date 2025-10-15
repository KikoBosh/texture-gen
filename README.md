# 🎨 Texture Generator

A lightweight **Python-based texture generator** that creates various procedural textures like noise, checkerboard, gradients, dots, solids, plus-shaped tiles, and even basic **3D-style heightmaps and normal maps** — all without external noise libraries.

---

## 🚀 Features

- 🌀 **Noise** textures (random grayscale)
- ♟️ **Checkered** patterns (custom or random two colors)
- 🌈 **Gradient** textures
- 🔵 **Dots** patterns
- 🟥 **Solid color** textures
- ➕ **Plus-shaped** solid texture
- 🧩 **3×3 grid** block texture
- 🧱 **3D-style heightmap** with generated normal map and color map

---

## 🧰 Installation

1. Clone the repository:
```bash
   git clone https://github.com/KikoBosh/texture-generator.git
   cd texture-generator
```

2. (Optional) Create a virtual environment (recommended if using uv):
```bash
   uv venv
   source .venv/bin/activate  # or .venv\Scripts\activate on Windows
```

3. Install required packages:
```bash
   pip install pillow numpy colorama
```

## 🖥️ Usage

### Option 1 — Run from terminal
```bash
python main.py
```

You'll be prompted to select a pattern and (if needed) enter color values.
> **Tip:** Use `cls` (Windows) or `clear` (Mac/Linux) to clear the terminal if needed.

### Option 2 — Import and call from Python
```python
from texture_generation import generate_texture

# Example: Generate a solid red 128x128 texture
generate_texture(128, 128, pattern='solid', name='texture', color=(255, 0, 0, 255))
```

Output will be saved inside the `/textures` folder.

## 🧱 Example Patterns

| Pattern | Description | Preview |
|---------|-------------|---------|
| `noise` | Random grayscale noise | ![noise](./examples/texture_noise.png) |
| `checkered` | Two-color alternating tiles | ![checkered](./examples/texture_checkered.png) |
| `gradient` | Smooth color blend | ![gradient](./examples/texture_gradient.png) |
| `dots` | Randomly placed color dots | ![dots](./examples/texture_dots.png) |
| `solid` | Single-color fill | ![solid](./examples/texture_solid.png) |
| `plus` | Plus (+) shaped fill | ![plus](./examples/texture_plus.png) |
| `grid3x3` | 9 evenly spaced squares | ![grid3x3](./examples/texture_grid3x3.png) |
| `3d_texture` | Heightmap, color, normal map simulation | ![heightmap](./examples/heightmap.png) ![color](./examples/color_texture.png) ![normal](./examples/normal_map.png) |

🪪 License
This project is licensed under the MIT License — see the [``LICENSE``](LICENSE) file for details.

MIT License © 2025 KikoBosh

## 💡 Ideas for Future Updates

- **More shapes**
- **GUI interface** using tkinter or customtkinter
- **CLI enhancements**

## 🧑‍💻 Author

> **[KikoBosh](https://github.com/KikoBosh)**  
> Creator of Texture Generator
