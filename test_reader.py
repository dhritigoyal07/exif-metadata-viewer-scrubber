
from io import BytesIO
from unittest.mock import patch

import piexif
from PIL import Image, ImageCms

from src.image_handler import validate_image
from src.metadata_reader import extract_metadata, convert_to_degrees
from src.metadata_scrubber import remove_metadata_from_upload

# 1. METADATA EXTRACTION TESTS

print("\n--- METADATA EXTRACTION TESTS ---")

gps_image = "test_folder/sample_with_gps.jpg"
no_exif_image = "test_folder/sample_no_exif.jpg"
no_gps_image = "test_folder/sample_without_gps.jpg"

gps_metadata = extract_metadata(gps_image)
no_exif_metadata = extract_metadata(no_exif_image)
no_gps_metadata = extract_metadata(no_gps_image)

assert gps_metadata["Camera Manufacturer"] == "Test Camera"
assert gps_metadata["Camera Model"] == "Sample Model"
assert gps_metadata["Latitude Decimal"] == 28.6
assert gps_metadata["Longitude Decimal"] == 77.2

assert no_exif_metadata == {}

assert no_gps_metadata["Camera Manufacturer"] == "Test Camera"
assert no_gps_metadata["Latitude"] is None
assert no_gps_metadata["Longitude"] is None

print("Metadata extraction tests passed.")

# 2. GPS CONVERSION TESTS

print("\n--- GPS CONVERSION TESTS ---")

valid_gps = convert_to_degrees(
    ((12, 1), (30, 1), (0, 1))
)

invalid_gps = convert_to_degrees(
    ((12, 1), (30, 0), (0, 1))
)

assert valid_gps == 12.5
assert invalid_gps is None

print("GPS conversion tests passed.")

# 3. CORRUPTED EXIF TEST


print("\n--- CORRUPTED EXIF TEST ---")

with patch(
    "src.metadata_reader.piexif.load",
    side_effect=ValueError("Corrupted EXIF")
):
    corrupted_result = extract_metadata(gps_image)

assert corrupted_result == {}

print("Corrupted EXIF handled safely.")

# 4. IMAGE VALIDATION TESTS

print("\n--- IMAGE VALIDATION TESTS ---")

# Valid JPEG test
with open(gps_image, "rb") as file:
    jpeg_valid, jpeg_error = validate_image(file)

assert jpeg_valid is True
assert jpeg_error is None

# Valid PNG test
png_image = BytesIO()

Image.new("RGB", (100, 100), color="blue").save(
    png_image,
    format="PNG"
)

png_image.seek(0)

png_valid, png_error = validate_image(png_image)

assert png_valid is True
assert png_error is None

# Invalid file test
invalid_file = BytesIO(b"This is not an image")

invalid_valid, invalid_error = validate_image(invalid_file)

assert invalid_valid is False
assert invalid_error is not None

# DecompressionBombWarning test
warning_image = BytesIO()

Image.new("RGB", (1, 2), color="red").save(
    warning_image,
    format="PNG"
)

warning_image.seek(0)

with patch("src.image_handler.Image.MAX_IMAGE_PIXELS", 1):
    warning_valid, warning_error = validate_image(warning_image)

assert warning_valid is False
assert warning_error == "Image exceeds the maximum allowed pixel limit."

# DecompressionBombError test
large_image = BytesIO()

Image.new("RGB", (3, 3), color="green").save(
    large_image,
    format="PNG"
)

large_image.seek(0)

with patch("src.image_handler.Image.MAX_IMAGE_PIXELS", 1):
    large_valid, large_error = validate_image(large_image)

assert large_valid is False
assert large_error == "Image is too large to process safely."

print("Image validation tests passed.")

# 5. JPEG METADATA REMOVAL TEST

print("\n--- JPEG METADATA REMOVAL TEST ---")

with open(gps_image, "rb") as file:
    cleaned_jpeg = remove_metadata_from_upload(file)

cleaned_jpeg.seek(0)

jpeg_metadata_after_cleaning = extract_metadata(cleaned_jpeg)

assert jpeg_metadata_after_cleaning == {}

cleaned_jpeg.seek(0)

with Image.open(cleaned_jpeg) as image:
    assert image.format == "JPEG"

print("JPEG metadata removal passed.")

# 6. PNG METADATA REMOVAL TEST

print("\n--- PNG METADATA REMOVAL TEST ---")

png_image.seek(0)

cleaned_png = remove_metadata_from_upload(png_image)

cleaned_png.seek(0)

assert extract_metadata(cleaned_png) == {}

cleaned_png.seek(0)

with Image.open(cleaned_png) as image:
    assert image.format == "PNG"

print("PNG metadata removal passed.")

# 7. ORIGINAL IMAGE PRESERVATION TEST

print("\n--- ORIGINAL IMAGE PRESERVATION TEST ---")

original_metadata = extract_metadata(gps_image)

assert original_metadata["Camera Manufacturer"] == "Test Camera"
assert original_metadata["Latitude Decimal"] == 28.6

print("Original image remains unchanged.")

# 8. IMAGE ORIENTATION TEST

print("\n--- IMAGE ORIENTATION TEST ---")

orientation_path = "test_folder/orientation_test.jpg"

with Image.open(orientation_path) as image:
    assert image.size == (100, 200)
    assert image.getexif().get(274) == 6

with open(orientation_path, "rb") as file:
    cleaned_orientation = remove_metadata_from_upload(file)

cleaned_orientation.seek(0)

with Image.open(cleaned_orientation) as image:
    assert image.size == (200, 100)
    assert image.getexif().get(274) is None

print("Image orientation correction passed.")

# 9. ICC PROFILE PRESERVATION TEST

print("\n--- ICC PROFILE TEST ---")

icc_path = "test_folder/icc_test.jpg"

with Image.open(icc_path) as image:
    original_icc = image.info.get("icc_profile")

assert original_icc is not None

with open(icc_path, "rb") as file:
    cleaned_icc_image = remove_metadata_from_upload(file)

cleaned_icc_image.seek(0)

with Image.open(cleaned_icc_image) as image:
    cleaned_icc = image.info.get("icc_profile")

assert cleaned_icc == original_icc

print("ICC profile preservation passed.")

# 10. PNG TRANSPARENCY TEST

print("\n--- PNG TRANSPARENCY TEST ---")

transparency_path = "test_folder/transparency_test.png"

with Image.open(transparency_path) as image:
    assert image.mode == "RGBA"
    original_alpha = image.getpixel((0, 0))[3]

assert original_alpha == 128

with open(transparency_path, "rb") as file:
    cleaned_transparent = remove_metadata_from_upload(file)

cleaned_transparent.seek(0)

with Image.open(cleaned_transparent) as image:
    assert image.mode == "RGBA"
    cleaned_alpha = image.getpixel((0, 0))[3]

assert cleaned_alpha == original_alpha

print("PNG transparency preservation passed.")

# 11. PALETTE PNG TRANSPARENCY TEST

print("\n--- PALETTE PNG TRANSPARENCY TEST ---")

palette_image = Image.new("P", (2, 2))

palette = [0] * 768
palette[0:6] = [255, 0, 0, 0, 0, 255]

palette_image.putpalette(palette)
palette_image.putdata([0, 1, 0, 1])

original_buffer = BytesIO()
palette_image.save(
    original_buffer,
    format="PNG",
    transparency=0
)

original_buffer.seek(0)

with Image.open(original_buffer) as image:
    assert image.mode == "P"
    original_pixels = image.convert("RGBA").tobytes()

original_buffer.seek(0)

cleaned_palette = remove_metadata_from_upload(original_buffer)
cleaned_palette.seek(0)

with Image.open(cleaned_palette) as image:
    assert image.mode == "RGBA"
    cleaned_pixels = image.tobytes()

assert cleaned_pixels == original_pixels

print("Palette PNG transparency preservation passed.")

# ALL TESTS COMPLETED

print("\n===================================")
print("ALL TESTS PASSED SUCCESSFULLY!")
print("===================================")