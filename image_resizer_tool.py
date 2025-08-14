import os
from PIL import Image
from tkinter import Tk, filedialog

output_folder = "output_images"
os.makedirs(output_folder, exist_ok=True)

def resize_image(image_path, width, height, output_format):
    with Image.open(image_path) as img:
        img = img.convert("RGB")
        img = img.resize((width, height), Image.LANCZOS)

        base_name = os.path.splitext(os.path.basename(image_path))[0]
        output_filename = base_name + "." + output_format.lower()
        output_path = os.path.join(output_folder, output_filename)
        img.save(output_path, output_format, quality=90)

        print(f"✅ Resized and saved: {output_filename}")

while True:
    print("\nOptions:")
    print("1. Select a single image")
    print("2. Select multiple images")
    print("3. Select a whole folder")

    try:
        choice = int(input("\nEnter your choice (1/2/3): "))
    except ValueError:
        print("❌ Invalid input. Try again.")
        continue

    try:
        width = int(input("Enter new width: "))
        height = int(input("Enter new height: "))
    except ValueError:
        print("❌ Width and height must be numbers.")
        continue

    output_format = input("Enter output format (jpeg/png/webp etc.): ").upper()

    Tk().withdraw()

    if choice == 1:
        img_path = filedialog.askopenfilename(title="Select an Image",
                                              filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp *.gif *.tiff *.webp")])
        if img_path:
            resize_image(img_path, width, height, output_format)

    elif choice == 2:
        img_paths = filedialog.askopenfilenames(title="Select Multiple Images",
                                                filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp *.gif *.tiff *.webp")])
        for path in img_paths:
            resize_image(path, width, height, output_format)

    elif choice == 3:
        folder_path = filedialog.askdirectory(title="Select Folder Containing Images")
        if folder_path:
            for file in os.listdir(folder_path):
                if file.lower().endswith((".jpg", ".jpeg", ".png", ".bmp", ".gif", ".tiff", ".webp")):
                    resize_image(os.path.join(folder_path, file), width, height, output_format)
    else:
        print("❌ Invalid choice.")

    cont = input("\nDo you want to resize more images? (y/n): ").lower()
    if cont != 'y':
        print("👋 Exiting program.")
        break
