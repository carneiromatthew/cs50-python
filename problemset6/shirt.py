import sys
import os
from PIL import Image, ImageOps

def main():

    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    input_file = sys.argv[1]
    output_file = sys.argv[2]


    allowed = [".jpg", ".jpeg", ".png"] ##we are checking the extensions to see whether they are allowed and equal in both files

    input_ext = os.path.splitext(input_file)[1].lower()
    output_ext = os.path.splitext(output_file)[1].lower()


    if input_ext not in allowed or output_ext not in allowed:
        sys.exit("Invalid output")

    if input_ext != output_ext:
        sys.exit("Input and output have different extensions")

    try:  ##here we open thephotos
        shirt = Image.open("shirt.png")
        photo = Image.open(input_file)
    except FileNotFoundError:
        sys.exit("Input does not exist")


    photo = ImageOps.fit(photo, shirt.size)


    photo.paste(shirt, mask=shirt)

    
    photo.save(output_file)


if __name__ == "__main__":
    main()
