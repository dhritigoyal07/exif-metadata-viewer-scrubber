from PIL import Image, UnidentifiedImageError


def validate_image(uploaded_file):
    try:
        uploaded_file.seek(0)

        with Image.open(uploaded_file) as image:
            image_format = image.format

            if image_format not in ["JPEG", "PNG"]:
                return False, "Only JPEG and PNG images are supported."

            image.verify()

        uploaded_file.seek(0)

        return True, None

    except (UnidentifiedImageError, OSError, ValueError):
        return False, "Invalid or corrupted image file."

    finally:
        uploaded_file.seek(0)