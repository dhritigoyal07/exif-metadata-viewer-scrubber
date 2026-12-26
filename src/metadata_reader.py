import piexif
from PIL import Image

def decode_value(value):
    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace").strip("\x00")
    return value

def convert_to_degrees(value):
    try:
        degrees = value[0][0] / value[0][1]
        minutes = value[1][0] / value[1][1]
        seconds = value[2][0] / value[2][1]

        decimal_degrees = degrees + (minutes / 60) + (seconds / 3600)

        return decimal_degrees
    except (ZeroDivisionError, IndexError, TypeError):
        return None

def extract_metadata(image_path):
    with Image.open(image_path) as image:
        exif_data = image.info.get("exif")

    if not exif_data:
        return {}

    try:
        exif_dict = piexif.load(exif_data)
    except (ValueError, TypeError, KeyError, ZeroDivisionError, OSError):
        return {}
    basic_info = exif_dict["0th"]
    gps_info = exif_dict.get("GPS", {})

    latitude_ref = gps_info.get(piexif.GPSIFD.GPSLatitudeRef)
    latitude = gps_info.get(piexif.GPSIFD.GPSLatitude)
    longitude_ref = gps_info.get(piexif.GPSIFD.GPSLongitudeRef)
    longitude = gps_info.get(piexif.GPSIFD.GPSLongitude)

    latitude_readable = None
    longitude_readable = None
    latitude_degrees = None
    longitude_degrees = None

    if latitude and longitude and latitude_ref and longitude_ref:
        latitude_ref = decode_value(latitude_ref)
        longitude_ref = decode_value(longitude_ref)

        latitude_degrees = convert_to_degrees(latitude)
        longitude_degrees = convert_to_degrees(longitude)

        if latitude_degrees is not None:
            if latitude_ref == "S":
                latitude_degrees = -latitude_degrees

        if longitude_degrees is not None:
            if longitude_ref == "W":
                longitude_degrees = -longitude_degrees

        latitude_readable = f"{abs(latitude_degrees):.6f}° {latitude_ref}"
        longitude_readable = f"{abs(longitude_degrees):.6f}° {longitude_ref}"

    make = basic_info.get(piexif.ImageIFD.Make)
    model = basic_info.get(piexif.ImageIFD.Model)
    date_taken = exif_dict.get("Exif", {}).get(piexif.ExifIFD.DateTimeOriginal)
    software = basic_info.get(piexif.ImageIFD.Software)

    make = decode_value(make)
    model = decode_value(model)
    date_taken = decode_value(date_taken)
    software = decode_value(software)

    metadata = {
        "Camera Manufacturer": make,
        "Camera Model": model,
        "Date Taken": date_taken,
        "Software": software,
        "Latitude": latitude_readable,
        "Longitude": longitude_readable,
        "Latitude Decimal": latitude_degrees,
        "Longitude Decimal": longitude_degrees
    }

    return metadata