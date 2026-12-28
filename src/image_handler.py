
import warnings
from PIL import Image, UnidentifiedImageError


Image.MAX_IMAGE_PIXELS = 25_000_000


def validate_image(uploaded_file):
    try:
        uploaded_file.seek(0)

        with warnings.catch_warnings():
            warnings.simplefilter(
                "error",
                Image.DecompressionBombWarning
            )

            with Image.open(uploaded_file) as image:
                image_format = image.format

                if image_format not in ["JPEG", "PNG"]:
                    return False, "Only JPEG and PNG images are supported."

                image.verify()

        uploaded_file.seek(0)

        return True, None

    except Image.DecompressionBombError:
        return False, "Image is too large to process safely."

    except Image.DecompressionBombWarning:
        return False, "Image exceeds the maximum allowed pixel limit."

    except (UnidentifiedImageError, OSError, ValueError):
        return False, "Invalid or corrupted image file."

    finally:
        uploaded_file.seek(0)
