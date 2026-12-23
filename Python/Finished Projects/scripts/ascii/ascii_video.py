"""ASCII-video generator"""

import cv2
import argparse
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

from ascii_color import ASCII_CHARS, convert_to_ascii

# constants
DEFAULT_WIDTH = 160
DEFAULT_FPS = 24
DEFAULT_CONTRAST = 1.3

# font settings in order to correctly display the text
FONT_PATH = "C:/Windows/Fonts/cour.ttf"
FONT_SIZE = 8

font = ImageFont.truetype(FONT_PATH, FONT_SIZE)

ascent, descent = font.getmetrics()
CHAR_WIDTH = int(round(font.getlength("M")))
CHAR_HEIGHT = ascent + descent


def load_video(path: Path):
    capture = cv2.VideoCapture(str(path))

    if not capture.isOpened():
        raise RuntimeError(f"Could not open video: {path}")

    return capture


# get video information
def get_video_info(capture):
    fps = capture.get(cv2.CAP_PROP_FPS)
    frame_count = int(capture.get(cv2.CAP_PROP_FRAME_COUNT))
    width = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT))

    duration = frame_count / fps if fps > 0 else 0

    return {
        "fps": fps,
        "frame_count": frame_count,
        "width": width,
        "height": height,
        "duration": duration,
    }


# extract video frames
# generator form to save on memory
def extract_frames(capture: cv2.VideoCapture, original_fps: float, target_fps: float):
    frame_interval = original_fps / target_fps

    frame_index = 0
    next_frame = 0

    while True:
        success, frame = capture.read()

        if not success:
            break

        if frame_index >= round(next_frame):
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            yield frame

            next_frame += frame_interval

        frame_index += 1


# render ascii frame only with pillow
def render_ascii_frame(ascii_image: str, color_image: Image.Image):
    rows = ascii_image.splitlines()

    width = len(rows[0]) * CHAR_WIDTH
    height = len(rows) * CHAR_HEIGHT

    output = Image.new("RGB", (int(width), int(height)), (0, 0, 0))
    draw = ImageDraw.Draw(output)

    for y, row in enumerate(rows):
        for x, char in enumerate(row):
            color = color_image.getpixel((x, y))

            draw.text((x * CHAR_WIDTH, y * CHAR_HEIGHT), char, fill=color, font=font)

    return output


# process video frames
def process_frames(capture, video_info, args):
    ascii_chars = ASCII_CHARS[::-1] if args.invert else ASCII_CHARS

    for frame in extract_frames(capture, video_info["fps"], args.fps):
        image = Image.fromarray(frame)

        ascii_image, color_image = convert_to_ascii(
            image=image,
            width=args.width,
            ascii_chars=ascii_chars,
            contrast=args.contrast,
            dithering=args.dither,
        )

        rendered_frame = render_ascii_frame(
            ascii_image=ascii_image, color_image=color_image
        )

        rendered_frame.save("rendered_frame.png")
        break


# validate positive integers
def positive_int(value):
    try:
        value = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError("Value must be an integer.")

    if value <= 0:
        raise argparse.ArgumentTypeError("Value must be positive.")

    return value


# validate positive floats
def positive_float(value):
    try:
        value = float(value)
    except ValueError:
        raise argparse.ArgumentTypeError("Value must be a number.")

    if value <= 0:
        raise argparse.ArgumentTypeError("Value must be positive.")

    return value


# parse command line arguments
def parse_args():
    parser = argparse.ArgumentParser(
        description="Convert videos into colored ASCII art."
    )

    parser.add_argument("video", type=Path, help="Path to the input video")

    parser.add_argument(
        "-w",
        "--width",
        type=positive_int,
        default=DEFAULT_WIDTH,
        help=f"Set the width of the ASCII output (default: {DEFAULT_WIDTH})",
    )

    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=Path("ascii_video.mp4"),
        help="Set the output video path",
    )

    parser.add_argument(
        "-i", "--invert", action="store_true", help="Invert the ASCII character ramp"
    )

    parser.add_argument(
        "-c",
        "--contrast",
        type=positive_float,
        default=DEFAULT_CONTRAST,
        help=f"Set the image contrast (default: {DEFAULT_CONTRAST})",
    )

    parser.add_argument("-d", "--dither", action="store_true", help="Enable dithering")

    parser.add_argument(
        "-f",
        "--fps",
        type=positive_float,
        default=DEFAULT_FPS,
        help=f"Set the target framerate (default: {DEFAULT_FPS})",
    )

    return parser.parse_args()


# main
# main function
def main():
    args = parse_args()

    # check input file
    if not args.video.is_file():
        raise FileNotFoundError(f"Video not found: {args.video}")

    capture = load_video(args.video)

    print("\nVideo opened successfully!")

    video_info = get_video_info(capture)

    if args.fps > video_info["fps"]:
        raise RuntimeError(
            "Can't choose more fps than there are already contained in the video."
        )

    #  video information
    print(f"Original FPS: {video_info['fps']:.2f}")
    print(f"Frame Count: {video_info['frame_count']}")
    print(f"Resolution: {video_info['width']}x{video_info['height']}")
    print(f"Duration: {video_info['duration']:.2f} seconds")

    process_frames(capture=capture, video_info=video_info, args=args)

    capture.release()


if __name__ == "__main__":
    main()
