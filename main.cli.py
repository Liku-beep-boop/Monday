import argparse
import os

from compressor import (
    compress_image,
    compress_video,
    compress_audio,
    compress_pdf
)
from config import load_limits

# ===============================
# Configuración
# ===============================

LIMITES_MB = load_limits()
OUTPUT_DIR = "output"

IMAGE_EXT = {"jpg", "jpeg", "png", "gif", "bmp", "webp", "tiff", "tif"}
VIDEO_EXT = {"mp4", "avi", "mov", "mkv", "wmv", "webm", "mpeg", "3gp"}
AUDIO_EXT = {"mp3", "wav", "aac", "ogg", "flac", "wma"}

os.makedirs(OUTPUT_DIR, exist_ok=True)

# ===============================
# Lógica de procesamiento
# ===============================

def procesar_archivo(path, dividir_pdf):
    if not os.path.isfile(path):
        print(f"[ERROR] File not found: {path}")
        return

    ext = path.split(".")[-1].lower()

    if ext not in LIMITES_MB:
        print(f"[SKIP] Unsupported format: {path}")
        return

    dst = os.path.join(OUTPUT_DIR, os.path.basename(path))
    max_mb = LIMITES_MB[ext]

    try:
        if ext in IMAGE_EXT:
            resultado = compress_image(path, dst, max_mb)

        elif ext in VIDEO_EXT:
            resultado = compress_video(path, dst, max_mb)

        elif ext in AUDIO_EXT:
            resultado = compress_audio(path, dst, max_mb)

        elif ext == "pdf":
            resultado = compress_pdf(path, dst, max_mb, dividir_pdf)

        else:
            resultado = "unsupported"

        print(f"[{resultado.upper()}] {os.path.basename(path)}")

    except Exception as e:
        print(f"[ERROR] {os.path.basename(path)} → {e}")

# ===============================
# CLI
# ===============================

def main():
    parser = argparse.ArgumentParser(
        prog="lunes",
        description="Lunes – File size compression tool (CLI)"
    )

    parser.add_argument(
        "files",
        nargs="+",
        help="Files to process"
    )

    parser.add_argument(
        "--split-pdf",
        action="store_true",
        help="Split PDF files into parts if compression is not enough"
    )

    args = parser.parse_args()

    print("Lunes CLI – processing files\n")

    for file_path in args.files:
        procesar_archivo(file_path, args.split_pdf)

    print("\nDone.")

# ===============================
# Entry point
# ===============================

if __name__ == "__main__":
    main()