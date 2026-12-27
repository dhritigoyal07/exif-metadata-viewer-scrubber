# EXIF Metadata Viewer & Scrubber

## 1. Project Overview

EXIF Metadata Viewer & Scrubber is a Python-based cybersecurity project focused on image privacy and digital forensics.

Digital photographs can contain embedded metadata such as camera details, timestamps, software information, and GPS coordinates. This application allows users to inspect EXIF metadata in images and remove it before sharing them.

The application provides a simple Streamlit interface for uploading, inspecting, and downloading cleaned images while keeping the original file unchanged.

## 2. Project Features

- Upload JPEG and PNG images.
- Extract and display available EXIF metadata.
- View camera manufacturer and model.
- Identify capture date and software information.
- Detect and display GPS coordinates when available.
- Highlight GPS information that may reveal location privacy.
- Remove EXIF metadata from uploaded images.
- Download the cleaned image.
- Preserve image orientation, ICC colour profiles, and PNG transparency.
- Keep the original uploaded image unchanged.

## 3. Technology Stack

- **Python:** Main programming language.
- **Pillow:** Image processing and manipulation.
- **piexif:** EXIF metadata extraction.
- **Streamlit:** Web-based user interface.

## 4. Project Structure

```text
exif-metadata-viewer-scrubber/
│
├── .streamlit/
│   └── config.toml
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

## 5. Installation and Setup

### Prerequisites
- Python 3.10 or later
- Git

### Steps

**1. Clone the repository**

```bash
git clone https://github.com/dhritigoyal07/exif-metadata-viewer-scrubber.git
```

**2. Navigate to the project directory**

```bash
cd exif-metadata-viewer-scrubber
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate the virtual environment**

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Run the application**

```bash
streamlit run app.py
```

The application will open in your default browser.

## 6. Current Project Status

**Core functionality implemented and tested.**

- EXIF metadata extraction.
- GPS metadata detection and coordinate conversion.
- JPEG and PNG image validation.
- EXIF metadata removal.
- Cleaned image generation and download.
- Image orientation and transparency preservation.
- Dark-themed Streamlit interface.

## 7. Limitations

- Currently supports JPEG and PNG images only.
- Metadata availability depends on the uploaded image.
- GPS information may not be present in every photograph.
- The scrubber targets EXIF metadata; it does not guarantee removal of every possible metadata type, such as XMP or other ancillary information.
- PDF support is not currently implemented.

## 8. Project Focus

**Domain:** Cybersecurity  
**Area:** Privacy and Digital Forensics  
**Language:** Python