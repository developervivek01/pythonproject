"""DAY 45 - Photo Editor"""

from PIL import Image, ImageFilter


name = input("Image name (e.g. photo.jpg): ")
img = Image.open(name)

while True:
    print("\n--- PHOTO EDITOR ---")
    print("1.Black & White")
    print("2.Blur")
    print("3.Rotate")
    print("4.Small size")
    print("5.Sketch")
    print("6.Exit")
    choice = input("Choose: ")

    if choice == "1":
        new = img.convert("L")

    elif choice == "2":
        blur = ImageFilter.GaussianBlur(5)
        new = img.filter(blur)

    elif choice == "3":
        new = img.rotate(90, expand=True)

    elif choice == "4":
        w, h = img.size
        new = img.resize((w // 2, h // 2))

    elif choice == "5":
        new = img.filter(ImageFilter.CONTOUR)

    elif choice == "6":
        print("Bye!")
        break

    else:
        print("Wrong choice")
        continue

    # save and open the new photo
    new.save("edited_" + name)
    new.show()
    print("Saved: edited_" + name)