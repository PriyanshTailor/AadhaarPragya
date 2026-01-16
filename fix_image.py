
from PIL import Image
import os

try:
    img = Image.open("assets/logo.png")
    img.save("assets/logo_fixed.png", "PNG")
    print("Image fixed and saved as assets/logo_fixed.png")
except Exception as e:
    print(f"Error fixing image: {e}")
