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
    -d, --dither      Toggle dithering.
    --html            Export colored ASCII as HTML.
    --html-output     Set the HTML output file path.

EXAMPLES:
    python ascii.py image.png -w 200
    python ascii.py image.png -i
    python ascii.py image.png -c 1.8
    python ascii.py image.png -w 200 -i -c 1.5 -o output.txt
    python ascii.py image.png -d
    python ascii.py image.png --html
    python ascii.py image.png --html -w 200

OUTPUT:
- The ASCII art is printed in the terminal.
- The result is automatically copied to the clipboard.
- The result is saved to a text file.
- Colored ASCII can additionally be exported as HTML.
"""

from PIL import Image, UnidentifiedImageError, ImageFont, ImageEnhance, ImageFilter
from pathlib import Path
import argparse

try:
    import pyperclip
except:
    print("Didn't manage to import pyperclip - no clipboard copying in windows")
import html

# ascii char correction
FONT_SIZE = 100

try:
    font = ImageFont.truetype("C:/Windows/Fonts/cour.ttf", FONT_SIZE)
    ascent, descent = font.getmetrics()
    CHAR_ASPECT_RATIO = font.getlength("M") / (ascent + descent)
except OSError:
    try:
        font = ImageFont.truetype(
            "/usr/share/fonts/liberation-mono-fonts/LiberationMono-Regular.ttf",
            FONT_SIZE,
        )
        ascent, descent = font.getmetrics()
        CHAR_ASPECT_RATIO = font.getlength("M") / (ascent + descent)
    except OSError:
        CHAR_ASPECT_RATIO = 0.53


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
HTML_OUTPUT_FILE = Path("colored_ascii.html")


def load_image(path: str | Path) -> Image.Image:
    with Image.open(path) as image:
        return image.convert("RGB")


def save_ascii(ascii_image: str, output_path: Path) -> None:
    output_path.write_text(ascii_image, encoding="utf-8")


def save_html(html_image: str, output_path: Path) -> None:
    output_path.write_text(html_image, encoding="utf-8")


def load_html_ascii(path: str | Path) -> str:
    return Path(path).read_text(encoding="utf-8")


def copy_to_clipboard(ascii_image: str):
    try:
        pyperclip.copy(ascii_image)
        print("ASCII-Image copied to clipboard")
    except pyperclip.PyperclipException as e:
        print(f"Clipboard copy skipped: {e}")


# Floyd-Steinberg dithering
def floyd_steinberg_dithering(
    image: Image.Image, ascii_chars: list[str]
) -> (
    str
):  # preserve the error caused by quantisation and distribute it over the neighbors

    width, height = image.size

    num_chars = len(ascii_chars)
    if num_chars < 2:
        raise ValueError("At least two ASCII characters are required.")

    # create a pixel matrix
    pixels = [
        [float(image.getpixel((x, y))) for x in range(width)] for y in range(height)
    ]

    rows = []

    for y in range(height):
        row = []

        for x in range(width):
            old_pixel = max(0, min(255, pixels[y][x]))

            # quantization
            index = round(old_pixel * (num_chars - 1) / 255)
            new_pixel = index * 255 / (num_chars - 1)

            row.append(ascii_chars[index])

            # calculate quantization error
            error = old_pixel - new_pixel

            # distribute the error
            if x + 1 < width:
                pixels[y][x + 1] += error * 7 / 16

            if y + 1 < height:
                if x > 0:
                    pixels[y + 1][x - 1] += error * 3 / 16

                pixels[y + 1][x] += error * 5 / 16

                if x + 1 < width:
                    pixels[y + 1][x + 1] += error * 1 / 16

        rows.append("".join(row))

    return "".join(rows)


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

    width, height = image.size

    ratio = height / width

    new_height = int(
        new_width * ratio * CHAR_ASPECT_RATIO
    )  # adjust height according to character aspect ratio

    resized_image = image.resize((new_width, max(1, new_height)))

    print(f"Output dimensions: {resized_image.size}")
    return resized_image


# function that turns each pixel into grayscale
def grayscale(image: Image.Image, contrast: float = 1.0) -> Image.Image:
    image = image.convert("L")
    image = ImageEnhance.Contrast(image).enhance(contrast)
    return image


"""ASCII conversion"""


# function to convert each grayscale pixel into the corresponding ASCII char
def characterize(
    image: Image.Image, ascii_chars: list[str], dithering: bool = False
) -> str:

    if not ascii_chars:
        raise ValueError("ASCII character list cannot be empty.")

    if dithering:
        return floyd_steinberg_dithering(image=image, ascii_chars=ascii_chars)

    pixels = image.get_flattened_data()

    characters = "".join(
        ascii_chars[pixel * len(ascii_chars) // 256] for pixel in pixels
    )

    return characters


def convert_to_ascii(
    image: Image.Image,
    width: int = DEFAULT_WIDTH,
    ascii_chars: list[str] = ASCII_CHARS,
    contrast: float = 1.3,
    dithering: bool = False,
) -> tuple[str, Image.Image]:

    image = resize_image(image, width)
    print("ASCII-dimension:", image.size)

    image = sharpen_image(image=image)

    # preserve RGB image for color output
    color_image = image.copy()

    # create grayscale image for ASCII conversion
    gray_image = grayscale(image, contrast=contrast)

    characters = characterize(
        image=gray_image,
        ascii_chars=ascii_chars,
        dithering=dithering,
    )

    rows = [
        characters[i : i + width] for i in range(0, len(characters), width)
    ]  # slice the character list into rows

    ascii_image = "\n".join(rows)

    return ascii_image, color_image


"""HTML conversion"""


# function to convert ASCII characters into colored HTML
def create_html_ascii(
    ascii_image: str, color_image: Image.Image, font_size: int = 8, inverting=False
) -> str:

    rows = ascii_image.splitlines()

    html_rows = []

    for y, row in enumerate(rows):
        html_row = []

        for x, char in enumerate(row):

            # get corresponding RGB pixel
            r, g, b = color_image.getpixel((x, y))

            # escape special HTML characters
            html_char = "&nbsp;" if char == " " else html.escape(char)

            if not inverting:
                # create colored HTML span
                html_row.append(
                    f'<span style="color: rgb({r}, {g}, {b});">{html_char}</span>'
                )
            else:
                # create colored HTML span
                html_row.append(
                    f'<span style="color: rgb({255 - r}, {255 - g}, {255 - b});">{html_char}</span>'
                )

        html_rows.append("".join(html_row))

    # combine rows into HTML document
    html_content = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Colored ASCII Art</title>
</head>
<body>
<pre style="
    font-family: 'Courier New', monospace;
    font-size: {font_size}px;
    line-height: {font_size}px;
    white-space: pre;
    display: inline-block;
    text-align: left;
    margin: 0;
">{chr(10).join(html_rows)}</pre>
</body>
</html>
"""

    return html_content


# function to display HTML directly in Google Colab
def display_html_ascii(html_image: str) -> None:
    from IPython.display import HTML, display

    display(HTML(html_image))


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
        "-i", "--invert", action="store_true", help="Invert the ASCII character ramp."
    )

    parser.add_argument(
        "-c",
        "--contrast",
        type=float,
        default=1.3,
        help="Image contrast factor (default: 1.3).",
    )

    parser.add_argument(
        "-d", "--dither", action="store_true", help="Enable Floyd-Steinberg dithering."
    )

    parser.add_argument(
        "--html",
        action="store_true",
        help="Export colored ASCII as HTML.",
    )

    parser.add_argument(
        "--html-output",
        type=Path,
        default=HTML_OUTPUT_FILE,
        help=f"HTML output path (default: {HTML_OUTPUT_FILE}).",
    )

    args = parser.parse_args()

    try:
        image = load_image(args.image)

        ascii_chars = invert_image(args.invert)

        ascii_image, color_image = convert_to_ascii(
            image,
            width=args.width,
            ascii_chars=ascii_chars,
            contrast=args.contrast,
            dithering=args.dither,
        )

    except (OSError, UnidentifiedImageError) as e:
        parser.error(f"Could not load image: {e}")

    except ValueError as e:
        parser.error(str(e))

    # print and save ASCII output
    print(ascii_image)

    copy_to_clipboard(ascii_image=ascii_image)

    save_ascii(ascii_image, args.output)
    print(f"\nSaved to {args.output}")

    # create and save HTML output
    if args.html:
        html_image = create_html_ascii(ascii_image, color_image, inverting=args.invert)

        save_html(html_image, args.html_output)

        print(f"Colored HTML saved to {args.html_output}")


if __name__ == "__main__":
    main()
