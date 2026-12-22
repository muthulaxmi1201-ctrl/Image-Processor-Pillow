
from PIL import Image, ImageFilter

def image_processor():
    print("==============================")
    print("       IMAGE PROCESSOR")
    print("==============================")

    image_path = input("Enter image file path: ")

    try:
        image = Image.open(image_path)
        print("\nImage loaded successfully!")
        print("Image Size:", image.size)

    except Exception as e:
        print("Error loading image:", e)
        return

    while True:
        print("\n===== IMAGE PROCESSING MENU =====")
        print("1. Resize Image")
        print("2. Rotate Image")
        print("3. Convert to Grayscale")
        print("4. Apply Blur Filter")
        print("5. Save Image")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            try:
                width = int(input("Enter new width: "))
                height = int(input("Enter new height: "))

                if width <= 0 or height <= 0:
                    print("Dimensions must be positive!")
                    continue

                image = image.resize((width, height))
                print("Image resized successfully!")

            except ValueError:
                print("Enter valid dimensions!")

        elif choice == "2":
            try:
                angle = float(input("Enter rotation angle: "))
                image = image.rotate(angle, expand=True)
                print("Image rotated successfully!")

            except ValueError:
                print("Enter a valid angle!")

        elif choice == "3":
            image = image.convert("L")
            print("Image converted to grayscale!")

        elif choice == "4":
            image = image.filter(ImageFilter.BLUR)
            print("Blur filter applied successfully!")

        elif choice == "5":
            output_path = input("Enter output file name: ")
            image.save(output_path)
            print("Image saved successfully!")

        elif choice == "6":
            print("Thank you for using Image Processor!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    image_processor()
