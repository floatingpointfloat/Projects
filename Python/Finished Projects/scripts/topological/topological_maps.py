from pathlib import Path
from PIL import Image

if not hasattr(Image, "ANTIALIAS"):
    Image.ANTIALIAS = Image.Resampling.LANCZOS

from contourheightmap import ContourHeightmap


def main():
    raw_in = (
        input("Please input the path to image to be converted: ").strip().strip("'\"")
    )
    input_path = str(Path(raw_in).expanduser())
    output_path = str(Path(input_path).with_name("output.png"))

    c = ContourHeightmap()
    c.contour(input_path, output_path)


if __name__ == "__main__":
    main()
