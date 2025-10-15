from texture_generation import generate_texture

def main():
    print("\n" + "="*60)
    print("🎨  TEXTURE GENERATOR")
    print("="*60)
    print("\n📋 Choose a pattern:\n")
    print("   1. 🌫️  noise")
    print("   2. ♟️  checkered")
    print("   3. 🌈  gradient")
    print("   4. ⚪  dots")
    print("   5. ▪️  solid (single color)")
    print("   6. ➕  plus (+ shaped)")
    print("   7. ⬜  grid3x3 (9 squares)")
    print("   8. 🗻  3D texture (heightmap + normal map)")
    print("\n" + "-"*60)
    
    choice = input("Enter number (1–8): ").strip()

    patterns = {
        "1": "noise",
        "2": "checkered",
        "3": "gradient",
        "4": "dots",
        "5": "solid",
        "6": "plus",
        "7": "grid3x3",
        "8": "3d_texture"
    }

    pattern = patterns.get(choice, "noise")
    print(f"✅ Selected pattern: {pattern}\n")
    print("-"*60)

    # Dimensions input
    print("\n📐 TEXTURE DIMENSIONS")
    print("-"*60)
    
    width_input = input("Enter width (default: 256): ").strip()
    width = int(width_input) if width_input else 256
    
    height_input = input("Enter height (default: 256): ").strip()
    height = int(height_input) if height_input else 256
    
    print(f"📏 Size: {width}x{height}px")

    # Color configuration
    if pattern not in ["checkered", "3d_texture"]:
        print("\n" + "="*60)
        print("🎨  COLOR CONFIGURATION")
        print("="*60)
        print("\n📝 Enter RGBA values (0–255)")
        print("   Format: R G B A")
        print("   Example: 150 200 255 100")
        print("\n💡 Tips:")
        print("   • Press Enter for default white (255 255 255 255)")
        print("   • Press Ctrl+C to cancel\n")
        print("-"*60)

        try:
            user_input = input("🎨 RGBA: ").strip()
            if not user_input:
                color = (255, 255, 255, 255)
                print("✨ Using default color: White (255, 255, 255, 255)")
            else:
                r, g, b, a = map(int, user_input.split())
                if all(0 <= val <= 255 for val in [r, g, b, a]):
                    color = (r, g, b, a)
                    print(f"✅ Color set: RGBA({r}, {g}, {b}, {a})")
                else:
                    print("⚠️  Values out of range (0-255), using default white")
                    color = (255, 255, 255, 255)
        except KeyboardInterrupt:
            print("\n\n🛑 Operation cancelled by user")
            print("="*60)
            print("Exiting gracefully...\n")
            exit(0)
        except Exception:
            print("❌ Invalid input format, using default white")
            color = (255, 255, 255, 255)
        
        print("-"*60)
    else:
        color = (255, 255, 255, 255)

    # Generate texture
    print("\n⚙️  Generating texture...")
    print("="*60 + "\n")
    generate_texture(width, height, pattern, color=color)

if __name__ == "__main__":
    main()