import sys
import random
from pyfiglet import Figlet

def main():
    if len(sys.argv)==1:  #arg 1 is just the figlet.py
        font=None
    elif len(sys.argv)==3 and sys.argv[1] in ("-f", "--font"):  #sys.argv{1} : checks that the first arg (after file name) is the following
        font=sys.argv[2]
    else:
        sys.exit("Invalid Usage")

    fig=Figlet()
    fonts =fig.getFonts()

    if font: #did the user specify a font
        if font not in fonts:
            sys.exit("Invalid Usage")
        fig.setFont(font=font) #setting figlet's font to my python's font only looked at if font is valid
    else:
        fig.setFont(font=random.choice(fonts))

    s=input("Input: ")
    print("Output: \n" , fig.renderText(s))

if __name__ == "__main__":
    main()
