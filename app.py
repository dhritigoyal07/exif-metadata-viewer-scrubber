import streamlit as st
from PIL import Image
from src.image_handler import validate_image
from src.metadata_reader import extract_metadata
from src.metadata_scrubber import remove_metadata_from_upload

# Page configuration
st.set_page_config(
    page_title="EXIF Metadata Viewer & Scrubber",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Application heading
st.title("EXIF Metadata Viewer & Scrubber")

st.markdown(
    "Inspect image metadata. Understand what information "
    "your images contain. Protect your privacy."
)

st.divider()

# Image uploader
st.subheader("Upload Image")
st.write("Select an image to begin inspecting its metadata.")

with st.container(border=True):
    uploaded_file = st.file_uploader(
        "Choose a JPG or PNG image",
        type=["jpg", "jpeg", "png"],
        help="Supported formats: JPEG and PNG"
    )

# Validate uploaded image
if uploaded_file is not None:

    is_valid, error_message = validate_image(uploaded_file)

    if is_valid:
        st.success("Image uploaded successfully!")

        st.subheader("Image Preview")

        image_col, details_col = st.columns([1.5, 1])

        with image_col:
            with st.container(border=True):
                st.image(
                    uploaded_file.getvalue(),
                    width=350
                )

        with details_col:
            with st.container(border=True):
                st.markdown("**File Information**")

                st.write("**File name:**")
                st.write(uploaded_file.name)

                st.write("**File size:**")
                st.write(f"{uploaded_file.size / 1024:.2f} KB")

                st.write("**File format:**")
                st.write(uploaded_file.type)

        # Extract EXIF metadata
        uploaded_file.seek(0)
        metadata = extract_metadata(uploaded_file)
        uploaded_file.seek(0)

        # Display metadata
        st.subheader("EXIF Metadata")

        if metadata:

            gps_keys = [
                "Latitude",
                "Longitude",
                "Latitude Decimal",
                "Longitude Decimal"
            ]

            # Display general metadata
            general_metadata = {
                key: value
                for key, value in metadata.items()
                if key not in gps_keys
            }

            metadata_items = list(general_metadata.items())

            for i in range(0, len(metadata_items), 2):
                cols = st.columns(2)

                for j in range(2):
                    if i + j < len(metadata_items):
                        key, value = metadata_items[i + j]

                        with cols[j]:
                            with st.container(border=True):
                                st.markdown(f"**{key}**")
                                st.write(value if value is not None else "Not available")

            # Display GPS information separately
            gps_data = {
                key: metadata[key]
                for key in gps_keys
                if metadata.get(key) is not None
            }

            st.subheader("GPS Location Data")

            if gps_data:
                st.warning(
                    "This image contains location information. "
                    "It may reveal where the photograph was taken."
                )

                with st.container(border=True):
                    for key, value in gps_data.items():
                        st.markdown(f"**{key}:** {value}")

            else:
                st.success("No GPS location data found in this image.")

        else:
            st.info("No EXIF metadata found in this image.")

        # Remove metadata
        st.subheader("Protect Your Privacy")

        st.write(
            "Remove EXIF metadata from your image before sharing it. "
            "Your original image will remain unchanged."
        )

        with st.container(border=True):

            st.markdown("**Metadata Removal**")
            st.write(
                "Create a cleaned copy of your image without its EXIF metadata."
            )

            if st.button("Remove Metadata"):

                try:
                    uploaded_file.seek(0)

                    cleaned_file = remove_metadata_from_upload(uploaded_file)

                    # Verify EXIF metadata removal
                    cleaned_file.seek(0)
                    cleaned_metadata = extract_metadata(cleaned_file)
                    cleaned_file.seek(0)

                    st.subheader("EXIF Removal Verification")

                    if cleaned_metadata:
                        st.warning("Some EXIF metadata is still present.")

                        st.markdown("**Metadata detected in cleaned image:**")

                        for key, value in cleaned_metadata.items():
                            st.write(f"**{key}:** {value}")

                    else:
                        st.success("EXIF metadata removed and verified successfully!")
                        st.info("Metadata reader result: No EXIF metadata found.")

                    cleaned_file.seek(0)

                    with Image.open(cleaned_file) as image:
                        mime_type = Image.MIME[image.format]

                    cleaned_file.seek(0)
                    
                    st.download_button(
                        label="Download Cleaned Image",
                        data=cleaned_file,
                        file_name=f"cleaned_{uploaded_file.name}",
                        mime=mime_type
                    )

                except Exception as error:
                    st.error(f"Unable to remove metadata: {error}")
    else:
        st.error(error_message)
