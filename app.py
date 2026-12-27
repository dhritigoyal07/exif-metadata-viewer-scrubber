
import streamlit as st
from src.image_handler import validate_image
from src.metadata_reader import extract_metadata
from src.metadata_scrubber import remove_metadata_from_upload

# Page configuration
st.set_page_config(
    page_title="EXIF Metadata Viewer & Scrubber",
    page_icon="🔍",
    layout="centered"
)

# Application heading
st.title("EXIF Metadata Viewer & Scrubber")

st.write(
    "Upload an image to inspect its metadata "
    "and remove unwanted information."
)

# Image uploader
uploaded_file = st.file_uploader(
    "Choose an image",
    type=["jpg", "jpeg", "png"]
)

# Validate uploaded image
if uploaded_file is not None:

    is_valid, error_message = validate_image(uploaded_file)

    if is_valid:
        st.success("Image uploaded successfully!")

        st.subheader("Image Preview")
        st.image(uploaded_file.getvalue(), use_container_width=True)

        st.write("**File name:**", uploaded_file.name)
        st.write("**File size:**", f"{uploaded_file.size / 1024:.2f} KB")
        # Extract EXIF metadata
        uploaded_file.seek(0)
        metadata = extract_metadata(uploaded_file)
        uploaded_file.seek(0)

        # Display metadata
        st.subheader("EXIF Metadata")

        if metadata:
            st.json(metadata)
        else:
            st.info("No EXIF metadata found in this image.")

        # Remove metadata
        st.subheader("Remove Metadata")

        if st.button("Remove Metadata"):

            uploaded_file.seek(0)

            cleaned_file = remove_metadata_from_upload(uploaded_file)

            st.success("Metadata removed successfully!")

            file_extension = uploaded_file.name.rsplit(".", 1)[-1].lower()

            mime_type = (
                "image/jpeg"
                if file_extension in ["jpg", "jpeg"]
                else "image/png"
            )

            st.download_button(
                label="Download Cleaned Image",
                data=cleaned_file,
                file_name=f"cleaned_{uploaded_file.name}",
                mime=mime_type
            )

    else:
        st.error(error_message)
