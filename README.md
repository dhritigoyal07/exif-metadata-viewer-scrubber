# EXIF Metadata Viewer & Scrubber

## 1. Project Overview

EXIF Metadata Viewer & Scrubber is a beginner-level cybersecurity project focused on privacy and digital forensics.

The application aims to extract and display metadata embedded in photographs and remove privacy-sensitive metadata before sharing images.

## 2. Project Objectives

- Extract EXIF metadata from images.
- Display camera and device information.
- Identify software tags and capture timestamps.
- Detect GPS coordinates, if available.
- Remove metadata from uploaded images.
- Verify whether metadata has been removed.
- Allow users to download cleaned images.

## 3. Technology Stack

- **Python:** Main programming language.
- **Pillow:** Image processing.
- **piexif:** EXIF metadata extraction and manipulation.
- **Streamlit:** User interface.

## 4. Project Structure

```text
exif-metadata-viewer-scrubber/
│
├── src/
│   ├── image_handler.py
│   ├── metadata_reader.py
│   └── metadata_scrubber.py
│
├── test_folder/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 5. Current Project Status

Currently in development.

## 6. Limitations

- PDF support is not currently implemented.
- Metadata availability depends on the uploaded image.
- GPS information may not be present in every photograph.
- Different image formats may store metadata differently.

## 7. Setup Instructions

Setup instructions will be added after implementation and testing.

## 8. Application Screenshots

Screenshots will be added after the application interface is developed.

## 9. What I Learned

This section will be updated throughout development to document the concepts, tools and techniques learned during the project.