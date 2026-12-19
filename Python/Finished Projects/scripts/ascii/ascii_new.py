"""
HOW TO USE:
- Open the terminal in the script directory.
- Run the script with the path to the image you want to convert.

BASIC USAGE:
    python ascii.py image.png

OPTIONS:
    -w, --width       Set the width of the ASCII output (default: 160).
    -o, --output      Set the output file path (default: ascii_art.txt).
    -i, --invert      Invert the ASCII character ramp.
    -c, --contrast    Set the image contrast (default: 1.3).

EXAMPLES:
    python ascii.py image.png -w 200
    python ascii.py image.png -i
    python ascii.py image.png -c 1.8
    python ascii.py image.png -w 200 -i -c 1.5 -o output.txt

OUTPUT:
- The ASCII art is printed in the terminal.
- The result is automatically copied to the clipboard.
- The result is saved to a text file.
"""

from PIL import Image, UnidentifiedImageError, ImageFont, ImageEnhance, ImageFilter
from pathlib import Path
import argparse
import pyperclip

# ascii char correction
FONT_PATH = "C:/Windows/Fonts/cour.ttf"
FONT_SIZE = 100

font = ImageFont.truetype(FONT_PATH, FONT_SIZE)

ascent, descent = font.getmetrics()

CHAR_WIDTH = font.getlength("M")
CHAR_HEIGHT = ascent + descent

CHAR_ASPECT_RATIO = CHAR_WIDTH / CHAR_HEIGHT

# used ascii characters
ASCII_CHARS = [
    " ",
    ".",
    "'",
    "`",
    "^",
    '"',
    ",",
    ":",
    ";",
    "I",
    "l",
    "!",
    "i",
    ">",
    "<",
    "~",
    "+",
    "_",
    "-",
    "?",
    "]",
    "[",
    "}",
    "{",
    "1",
    ")",
    "(",
    "|",
    "\\",
    "/",
    "t",
    "f",
    "j",
    "r",
    "x",
    "n",
    "u",
    "v",
    "c",
    "z",
    "X",
    "Y",
    "U",
    "J",
    "C",
    "L",
    "Q",
    "0",
    "O",
    "Z",
    "m",
    "w",
    "q",
    "p",
    "d",
    "b",
    "k",
    "h",
    "a",
    "o",
    "*",
    "#",
    "M",
    "W",
    "&",
    "8",
    "%",
    "B",
    "@",
    "$",
]
DEFAULT_WIDTH = 160
OUTPUT_FILE = Path("ascii_art.txt")


def load_image(path: str | Path) -> Image.Image:
    with Image.open(path) as image:
        return image.convert("RGB")


def save_ascii(ascii_image: str, output_path: Path) -> None:
    output_path.write_text(ascii_image, encoding="utf-8")


def copy_to_clipboard(ascii_image: str):
    pyperclip.copy(ascii_image)
    print("ASCII-Image copied to clipboard")


def sharpen_image(
    image: Image.Image, radius: float = 1.5, percent: int = 150, threshold: int = 3
) -> Image.Image:
    return image.filter(
        ImageFilter.UnsharpMask(radius=radius, percent=percent, threshold=threshold)
    )


# function that resizes the image to the correct format
def resize_image(image: Image.Image, new_width: int) -> Image.Image:
    print(f"Input dimensions: {image.size}")
    print(f"Target width: {new_width}")

    if new_width <= 0:
        raise ValueError("Image width must be greater than zero.")

    width, height = image.size
    ratio = (
        height / width
    )  # find the ratio to allow the height to be adjusted according to the new_width
    new_height = int(
        new_width * ratio * CHAR_ASPECT_RATIO
    )  # the CHAR_ASPECT_RATIO is for the adjustment (should work with monospace fonts?)
    resized_image = image.resize((new_width, max(1, new_height)))

    print(f"Output dimensions: {resized_image.size}")
    return resized_image


# function that turnes each pixel into grayscale
def grayscale(image: Image.Image, contrast: float = 1.0) -> Image.Image:
    image = image.convert("L")
    image = ImageEnhance.Contrast(image).enhance(contrast)
    return image


"""ASCII conversion"""


# function to convert each "grayscaled_pixel" into the corresponding ascii char
def characterize(image: Image.Image, ascii_chars: list[str]) -> str:
    if not ascii_chars:
        raise ValueError("ASCII character list cannot be empty.")

    pixels = (
        image.get_flattened_data()
    )  # returns a list with the grayscale value of each pixel

    # transform the pixels into the corresponding ascii char
    # from the list for each pixel in the created pixel list
    characters = "".join(
        ascii_chars[pixel * len(ascii_chars) // 256] for pixel in pixels
    )
    return characters


def convert_to_ascii(
    image: Image.Image,
    width: int = DEFAULT_WIDTH,
    ascii_chars: list[str] = ASCII_CHARS,
    contrast: float = 1.3,
) -> str:
    image = resize_image(image, width)
    print("ASCII-dimension:", image.size)
    image = sharpen_image(image=image)
    image = grayscale(image, contrast=contrast)
    characters = characterize(image, ascii_chars)

    rows = [
        characters[i : i + width] for i in range(0, len(characters), width)
    ]  # slice the character list into rows

    return "\n".join(rows)


# for the argparser
def positive_int(value: str) -> int:
    number = int(value)
    if number <= 0:
        raise argparse.ArgumentTypeError("Width must be greater than zero.")
    return number


def invert_image(toggled: bool, ascii_chars: list[str] = ASCII_CHARS) -> list[str]:
    return ascii_chars[::-1] if toggled else ascii_chars


def main():
    parser = argparse.ArgumentParser(description="Convert an image into ASCII art.")

    parser.add_argument("image", type=Path, help="Path to the input image.")

    parser.add_argument(
        "-w",
        "--width",
        type=positive_int,
        default=DEFAULT_WIDTH,
        help=f"Width of the ASCII output (default: {DEFAULT_WIDTH}).",
    )

    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=OUTPUT_FILE,
        help=f"Output file path (default: {OUTPUT_FILE}).",
    )

    parser.add_argument(
        "-i", "--invert", action="store_true", help="Invert the ASCII image."
    )

    parser.add_argument(
        "-c",
        "--contrast",
        type=float,
        default=1.3,
        help="Contrast enhancement factor (default: 1.3).",
    )

    args = parser.parse_args()

    try:
        image = load_image(args.image)
        ascii_chars = invert_image(args.invert)
        ascii_image = convert_to_ascii(
            image, width=args.width, ascii_chars=ascii_chars, contrast=args.contrast
        )

    except (OSError, UnidentifiedImageError) as e:
        parser.error(f"Could not load image: {e}")

    except ValueError as e:
        parser.error(str(e))

    print(ascii_image)
    copy_to_clipboard(ascii_image=ascii_image)

    save_ascii(ascii_image, args.output)
    print(f"\nSaved to {args.output}")


if __name__ == "__main__":
    main()
