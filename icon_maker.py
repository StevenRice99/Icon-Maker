import argparse
import logging
import os
from PIL import Image

# The default folder of background images.
BACKGROUNDS = "Backgrounds"

# The default folder of foreground images.
FOREGROUNDS = "Foregrounds"

# The default folder to save the created icons to.
RESULTS = "Results"

# The default size to make the icons in pixels.
SIZE = 128


def icon_maker(
        background: str = BACKGROUNDS,
        foreground: str = FOREGROUNDS,
        results: str = RESULTS,
        size: int = SIZE
) -> int:
    """
    Make icons by overlaying foreground images on top of background images.
    :param background: The folder of background images.
    :type background: str
    :param foreground: The folder of foreground images.
    :type foreground: str
    :param results: The folder to save the created icons to.
    :type results: str
    :param size: The size to make the icons in pixels.
    :type size: int
    :return: The number of images which were created.
    :rtype: int
    """
    # Get the background images.
    if not os.path.exists(background):
        logging.error(f"Backgrounds folder '{background}' does not exist.")
        return 0
    backgrounds = [f for f in os.listdir(background) if os.path.isfile(os.path.join(background, f))]
    if not backgrounds:
        logging.error(f"Backgrounds folder '{background}' is empty.")
        return 0
    # Get the foreground images.
    if not os.path.exists(foreground):
        logging.error(f"Foregrounds folder '{foreground}' does not exist.")
        return 0
    foregrounds = [f for f in os.listdir(foreground) if os.path.isfile(os.path.join(foreground, f))]
    if not foregrounds:
        logging.error(f"Foregrounds folder '{foreground}' is empty.")
        return 0
    if size < 1:
        logging.error(f"Size {size} is invalid; setting to 1 pixel.")
    # Create the icons, naming them "X.png" where X is their number in the results folder.
    created = 0
    for f in foregrounds:
        for b in backgrounds:
            try:
                # Construct the full paths to the image files.
                bg_path = os.path.join(background, b)
                fg_path = os.path.join(foreground, f)
                # Open the images, ensuring they are in RGBA mode for transparency.
                bg_img = Image.open(bg_path).convert("RGBA")
                fg_img = Image.open(fg_path).convert("RGBA")
                # Resize both images to the target size using a high-quality filter.
                icon_size = (size, size)
                bg_img_resized = bg_img.resize(icon_size, Image.Resampling.LANCZOS)
                fg_img_resized = fg_img.resize(icon_size, Image.Resampling.LANCZOS)
                # Create the composite icon by alpha compositing the foreground over the background.
                icon = Image.alpha_composite(bg_img_resized, fg_img_resized)
                # Move to the next index after it was successfully created to name the file.
                created += 1
                # After a successful creation, ensure the results folder exists.
                os.makedirs(results, exist_ok=True)
                # The path to save to.
                p = os.path.join(results, f"{created}.png")
                # Save the created PNG file.
                icon.save(p, "PNG")
                logging.info(f"Created '{p}'.")
            except Exception as e:
                logging.error(f"Failed to create an icon using '{f}' and '{b}': {e}")
                return created
    logging.info(f"Created {created} icons saved to '{results}'.")
    return created


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Icon maker")
    parser.add_argument("-b", "--background", type=str, default=BACKGROUNDS, help="The folder of background images.")
    parser.add_argument("-f", "--foreground", type=str, default=FOREGROUNDS, help="The folder of foreground images.")
    parser.add_argument("-r", "--results", type=str, default=RESULTS, help="The folder to save the created icons to.")
    parser.add_argument("-s", "--size", type=int, default=SIZE, help="The size to make the icons in pixels.")
    args = parser.parse_args()
    icon_maker(args.background, args.foreground, args.results, args.size)
