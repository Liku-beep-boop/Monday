import os
import shutil
import subprocess
from PIL import Image
from PyPDF2 import PdfReader, PdfWriter

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FFMPEG = os.path.join(BASE_DIR, "ffmpeg.exe")
GS = os.path.join(BASE_DIR, "gswin64c.exe")

def size_mb(path):
    return os.path.getsize(path) / (1024 * 1024)

def copiar_original(src, dst):
    shutil.copy2(src, dst)

# =========================
# Image
# =========================
def compress_image(src, dst, max_mb):
    if size_mb(src) <= max_mb:
        copiar_original(src, dst)
        return "copied"

    img = Image.open(src)
    quality = 85

    while quality >= 20:
        img.save(dst, optimize=True, quality=quality)
        if size_mb(dst) <= max_mb:
            return "compressed"
        quality -= 5

    copiar_original(src, dst)
    return "failed"

# =========================
# Video
# =========================
def compress_video(src, dst, max_mb):
    if size_mb(src) <= max_mb:
        copiar_original(src, dst)
        return "copied"

    subprocess.run([
        FFMPEG, "-y", "-i", src,
        "-vcodec", "libx264",
        "-crf", "28",
        "-preset", "medium",
        dst
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    if size_mb(dst) <= max_mb:
        return "compressed"

    copiar_original(src, dst)
    return "failed"

# =========================
# Audio
# =========================
def compress_audio(src, dst, max_mb):
    if size_mb(src) <= max_mb:
        copiar_original(src, dst)
        return "copied"

    subprocess.run([
        FFMPEG, "-y", "-i", src,
        "-ab", "128k",
        dst
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    if size_mb(dst) <= max_mb:
        return "compressed"

    copiar_original(src, dst)
    return "failed"

# =========================
# PDF
# =========================
def dividir_pdf_en_partes(src, max_mb, output_dir):
    reader = PdfReader(src)
    writer = PdfWriter()
    part = 1

    for page in reader.pages:
        writer.add_page(page)
        temp = os.path.join(output_dir, "_tmp.pdf")

        with open(temp, "wb") as f:
            writer.write(f)

        if size_mb(temp) >= max_mb:
            final = os.path.join(
                output_dir,
                f"{os.path.splitext(os.path.basename(src))[0]}_part{part}.pdf"
            )
            os.rename(temp, final)
            writer = PdfWriter()
            part += 1

    if writer.pages:
        final = os.path.join(
            output_dir,
            f"{os.path.splitext(os.path.basename(src))[0]}_part{part}.pdf"
        )
        with open(final, "wb") as f:
            writer.write(f)

def compress_pdf(src, dst, max_mb, dividir=False):
    if size_mb(src) <= max_mb:
        copiar_original(src, dst)
        return "copied"

    subprocess.run([
        GS,
        "-sDEVICE=pdfwrite",
        "-dCompatibilityLevel=1.4",
        "-dPDFSETTINGS=/ebook",
        "-dNOPAUSE", "-dBATCH",
        f"-sOutputFile={dst}",
        src
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    if size_mb(dst) <= max_mb:
        return "compressed"

    if dividir:
        dividir_pdf_en_partes(src, max_mb, os.path.dirname(dst))
        return "split"

    copiar_original(src, dst)
    return "failed"