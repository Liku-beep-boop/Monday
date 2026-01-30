# Lunes

**Lunes** is a Windows desktop application designed to automatically compress files according to predefined size limits, using a simple graphical interface and a workflow oriented toward non-technical users.

The project aims to simplify compliance with common file size restrictions found in administrative and corporate environments (email attachments, upload portals, internal systems).

---

## Features

- Simple graphical user interface (Tkinter)
- Automatic file type detection
- Compression **only when the file exceeds the allowed size**
- Direct copy of the original file if it already meets the limit
- Support for:
  - 📄 PDF
  - 🖼️ Images
  - 🎬 Video
  - 🎵 Audio
- Optional PDF splitting when compression alone is not sufficient
- Progress bar during processing
- Quick access to the output folder
- Portable Windows executable

---

## File size limits by format

Limits are defined in `limits.py` and can be adjusted as needed.

---

## Behavior

- If a file **does not exceed the size limit**, it is copied without modification.
- If a file **exceeds the size limit**, compression is applied.
- For PDF files:
  - If compression cannot reduce the file below the limit, an option is available to **split the PDF into parts of up to 10 MB**.

---

## Technologies used

- Python 3.11+
- Tkinter (GUI)
- Pillow (image processing)
- FFmpeg (audio and video)
- Ghostscript (PDF compression)
- PyPDF2 (PDF splitting)
- PyInstaller (executable generation)

---

## Installation (development mode)

Clone the repository and run:

```bash
py -m pip install -r requirements.txt
py main.py
