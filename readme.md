# Char Image

A project for rendering images by mapping pixel intensities to a set of characters.

## Description

The idea behind this project is to implement a kind of filter that, when applied to a grayscale image, returns an (artistic) version of it where pixel intensities are replaced by characters. In other words, low intensity values will be replaced by "light" characters (e.g., `.,-:;`), while high intensity values will be replaced by "dense" ones (e.g., `#$@`).

![Sample input image.](docs/sample-image-gray.jpeg)
![Sample output image.](docs/sample-image-char.jpeg)

Additionally, two modules are provided. The first is a sample application where a user can experiment by changing the character set, the font, and its size, and visualize the results of applying the filter to a video stream. The second module allows the user to discover "interesting" mappings between pixel intensity values and the given set of characters, based on the selected font.

It is also worth noting that the font used **must be** monospaced; that is, each character must have exactly the same width.

## Setup

Clone this repository. Then you can install core dependencies by using `pip install -r requirements.txt` or, for installing all dependencies, `pip install -r requirements-all.txt`. Extra dependencies are only needed if you are intended to run `sample_app.py` or `research.py` modules.

## The renderer

The `renderer.py` module defines a class named `CharImageRenderer`, which implements a `render` method. This method takes a grayscale image as input and transforms it into a new version, where pixel intensities of the input are replaced by characters that best match them.

An instance of `CharImageRenderer` must be initialized by providing a set of characters (which will be used to map pixel intensities), a font (whose glyphs must be monospaced) and a font size, and the dimensions (width and height) of the input images.

## Sample app

The `sample_app.py` module can be used to see how the filter does work. It allows the user to set the font type and size used to render the characters, the character set used for mapping intensity values, and set a video source the filter is applied to.

Also, user can alternate between three modes: `normal`, `equalize`, and `normalize`, in order to preprocess the input grayscale video frame. Lastly, user can also alternate input/output foreground and background colors (i.e., white characters over a black background, or black characters over a white background).

*Sample 1 - White characters over a black background*

![Sample input video.](docs/sample-video1-gray.gif)
![Sample output video.](docs/sample-video1-char.gif)

*Sample 2 - Black characters over a white background*

![Sample input video.](docs/sample-video2-gray.gif)
![Sample output video.](docs/sample-video2-char.gif)

### Usage

From root folder, type `python src/sample_app.py`. You can also set input parameters such as `shade_chars`, `font_path`, `font_size` and `video_source`. Type `python src/sample_app.py --help` for getting help about the input parameters.

## A bit of research

TODO: to be added

TODO: ` ,;?zS%@`

### Usage

From root folder, type `python src/research.py`. You can also set input parameters such as `n_shades`, `font_path`, `chars_set` and `use_gaussian_kernel`. Type `python src/research.py --help` for getting help about the input parameters.
