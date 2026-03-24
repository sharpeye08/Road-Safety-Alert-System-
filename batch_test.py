import glob
from main import analyze_image

images = glob.glob("./test_images/*.jpg")

for img_path in images:
    print(f"\n{"="*50}")
    print(f"Analyzing :{img_path}")
    analyze_image(img_path)

    