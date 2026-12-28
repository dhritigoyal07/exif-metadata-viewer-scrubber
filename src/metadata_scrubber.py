from PIL import Image, ImageOps
from io import BytesIO


def remove_metadata_from_upload(uploaded_file):
    uploaded_file.seek(0)

    with Image.open(uploaded_file) as image:
        image_format = image.format

        image = ImageOps.exif_transpose(image)

        # Preserve palette PNG colors and transparency
        if image_format == "PNG" and image.mode == "P":
            image = image.convert("RGBA")

        image.load()

        icc_profile = image.info.get("icc_profile")

        cleaned_image = image.copy()
        cleaned_image.info = {}

        output = BytesIO()

        if image_format == "JPEG":
            if cleaned_image.mode not in ("RGB", "L"):
                cleaned_image = cleaned_image.convert("RGB")

            cleaned_image.save(
                output,
                format="JPEG",
                quality=95,
                icc_profile=icc_profile
            )

        elif image_format == "PNG":
            cleaned_image.save(
                output,
                format="PNG",
                icc_profile=icc_profile
            )

        else:
            raise ValueError("Unsupported image format.")

        output.seek(0)

        return output