import cv2
import fire

from renderer import CharImageRenderer


def main(shade_chars: str = " ,;?zS%@", font_path: str = "res/unifont-15.1.05.otf", font_size: int = 16, video_source: int | str = 0):
    video = cv2.VideoCapture(video_source)
    src_width = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
    src_height = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))

    charimage_renderer = CharImageRenderer(
        shade_chars,
        font_path,
        font_size,
        src_width,
        src_height,
    )

    modes = ["normal", "equalize", "normalize"]
    mode_idx = 0
    invert_source = False
    invert_result = False

    print("press:")
    print("Q   to equalize/normalize")
    print("W   to invert source")
    print("E   to invert result")
    print("Esc to exit")

    while video.isOpened():
        read, frame = video.read()

        if not read:
            continue

        frame_gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        match modes[mode_idx]:
            case "equalize":
                frame_gray = cv2.equalizeHist(frame_gray)

            case "normalize":
                frame_gray = cv2.normalize(frame_gray, None, 0, 255, cv2.NORM_MINMAX)

        cv2.imshow("gray", frame_gray)

        if invert_source:
            frame_gray = 255 - frame_gray

        chars_frame = charimage_renderer.render(frame_gray)

        if invert_result:
            chars_frame = 255 - chars_frame

        cv2.imshow("chars", chars_frame)

        key = cv2.waitKey(1) & 0xFF

        if key == 27:  # Esc
            break

        elif key == ord("q"):
            mode_idx = (mode_idx + 1) % len(modes)
            print(f"mode={modes[mode_idx]}")

        elif key == ord("w"):
            invert_source = not invert_source
            print(f"invert source={invert_source}")

        elif key == ord("e"):
            invert_result = not invert_result
            print(f"invert result={invert_result}")

    video.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    fire.Fire(main)
