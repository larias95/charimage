import string
from collections import defaultdict

import cv2 as cv
import fire
import numpy as np
from PIL import Image, ImageDraw

from utils import load_font

FONT_SIZE = 16


def mean_kernel(width, height):
    return np.full((height, width), 1 / (width * height))


def gaussian_kernel(width, height):
    kern_h = cv.getGaussianKernel(width, 0.25 * width)
    kern_v = cv.getGaussianKernel(height, 0.25 * height)
    return kern_h.T * kern_v


def main(n_shades: int = 16, font_path: str = "res/unifont-15.1.05.otf", chars_set: str = None, use_gaussian_kernel: bool = False):
    font, width, height, _ = load_font(font_path, FONT_SIZE)
    image = Image.new("L", (width, height), "black")
    canvas = ImageDraw.Draw(image)

    if use_gaussian_kernel:
        kernel = gaussian_kernel(width, height)

    else:
        kernel = mean_kernel(width, height)

    if chars_set is None:
        chars_set = string.ascii_letters + string.digits + string.punctuation + " "

    chart = defaultdict(str)

    for c in chars_set:
        canvas.rectangle((0, 0, width, height), "black")
        canvas.text((0, 0), c, "white", font)
        mean_value = np.sum(kernel * np.array(image))
        chart[mean_value] += c

    chart = dict(sorted(chart.items()))

    for val, chrs in chart.items():
        print(f"{val:3.2f} {chrs}")
    print()

    shade_values = np.quantile(list(chart.keys()), np.linspace(0, 1, n_shades), method="closest_observation")

    for val in shade_values:
        print(f"{val:3.2f} {chart[val]}")
    print()


if __name__ == "__main__":
    fire.Fire(main)
