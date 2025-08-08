from PIL import ImageFont


def load_font(path: str, size: int):
    font = ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.BASIC)
    width = int(font.getlength(" "))
    asc, des = font.getmetrics()
    height = asc + abs(des)
    vspacing = abs(des)
    return font, width, height, vspacing
