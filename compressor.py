import os, subprocess
import shutil
from PIL import Image
from limits import LIMITES_MB
from PyPDF2 import PdfReader, PdfWriter


FFMPEG = "ffmpeg.exe"
GS = "gswin64c.exe"

def size_mb(path):
    return os.path.getsize(path) / (1024 * 1024)

def copiar_original(src, dst):
    shutil.copy2(src, dst)

def size_mb(path):
    return os.path.getsize(path) / (1024 * 1024)

def compress_image(src, dst, max_mb):
    if size_mb(src) <= max_mb:
        copiar_original(src, dst)
        return "copiado"

    img = Image.open(src)
    quality = 85

    while quality >= 20:
        img.save(dst, optimize=True, quality=quality)
        if size_mb(dst) <= max_mb:
            return "comprimido"
        quality -= 5

    copiar_original(src, dst)
    return "fallo"

def compress_video(src, dst, max_mb):
    if size_mb(src) <= max_mb:
        copiar_original(src, dst)
        return "copiado"

    subprocess.run([
        FFMPEG, "-y", "-i", src,
        "-vcodec", "libx264",
        "-crf", "28",
        "-preset", "medium",
        dst
    ])

    if size_mb(dst) <= max_mb:
        return "comprimido"

    copiar_original(src, dst)
    return "fallo"


def compress_audio(src, dst, max_mb):
    if size_mb(src) <= max_mb:
        copiar_original(src, dst)
        return "copiado"

    subprocess.run([
        FFMPEG, "-y", "-i", src,
        "-ab", "128k",
        dst
    ])

    if size_mb(dst) <= max_mb:
        return "comprimido"

    copiar_original(src, dst)
    return "fallo"


def compress_pdf(src, dst, max_mb, dividir=False):
    if size_mb(src) <= max_mb:
        copiar_original(src, dst)
        return "copiado"

    subprocess.run([
        GS,
        "-sDEVICE=pdfwrite",
        "-dCompatibilityLevel=1.4",
        "-dPDFSETTINGS=/ebook",
        "-dNOPAUSE", "-dBATCH",
        f"-sOutputFile={dst}",
        src
    ])

    if size_mb(dst) <= max_mb:
        return "comprimido"

    if dividir:
        dividir_pdf_en_partes(src, max_mb, os.path.dirname(dst))
        return "dividido"

    copiar_original(src, dst)
    return "fallo"

def dividir_pdf_en_partes(src, max_mb, output_dir):
    reader = PdfReader(src)
    writer = PdfWriter()
    parte = 1
    paginas = 0

    for page in reader.pages:
        writer.add_page(page)
        temp_path = os.path.join(output_dir, f"parte_temp.pdf")

        with open(temp_path, "wb") as f:
            writer.write(f)

        if size_mb(temp_path) >= max_mb:
            final_path = os.path.join(
                output_dir,
                f"{os.path.splitext(os.path.basename(src))[0]}_parte{parte}.pdf"
            )
            os.rename(temp_path, final_path)
            writer = PdfWriter()
            parte += 1

    if writer.pages:
        final_path = os.path.join(
            output_dir,
            f"{os.path.splitext(os.path.basename(src))[0]}_parte{parte}.pdf"
        )
        with open(final_path, "wb") as f:
            writer.write(f)
