from PIL import Image


def remove_metadata(input_path, output_path):
    with Image.open(input_path) as image:
        image.load()

        cleaned_image = Image.new(image.mode, image.size)
        cleaned_image.putdata(list(image.getdata()))

        cleaned_image.save(output_path, format="JPEG", quality=95)