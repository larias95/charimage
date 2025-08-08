import numpy as np
from PIL import Image, ImageDraw

from utils import load_font


class CharImageRenderer:
    def __init__(
        self,
        shade_chars: str,
        font_path: str,
        font_size: int,
        src_width: int,
        src_height: int,
    ):
        font, font_width, font_height, vspacing = load_font(font_path, font_size)
        n_cols = round(src_width / font_width)
        n_rows = round(src_height / font_height)
        target = Image.new("L", (src_width, src_height), "black")
        canvas = ImageDraw.Draw(target)

        self._shade_chars = shade_chars
        self._font = font
        self._vspacing = vspacing
        self._n_cols = n_cols
        self._n_rows = n_rows
        self._target = target
        self._canvas = canvas

    def render(self, src: Image.Image | np.ndarray):
        if isinstance(src, np.ndarray):
            src = Image.fromarray(src)
            return_np = True

        else:
            return_np = False

        src_resized = src.resize((self._n_cols, self._n_rows), Image.Resampling.BOX)
        chars = self._map_tones(src_resized.getdata())
        text = self._wrap_chars(chars)
        self._canvas.rectangle((0, 0, src.width, src.height), "black")
        self._canvas.text((0, 0), text, "white", self._font, spacing=self._vspacing)

        if return_np:
            return np.array(self._target)

        return self._target.copy()

    def _map_tones(self, data_array):
        chars = []
        for value in data_array:
            i = int((value / 256.0) * len(self._shade_chars))
            chars.append(self._shade_chars[i])
        return "".join(chars)

    def _wrap_chars(self, chars):
        lines = []
        for i in range(self._n_rows):
            line = chars[i * self._n_cols : (i + 1) * self._n_cols]
            lines.append(line)
        return "\n".join(lines)
