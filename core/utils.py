import os
import uuid
from django.utils.text import slugify

def safe_filename(base: str, ext: str):
    """
    Генерация безопасного имени файла: slug + uuid + ext
    """
    base_slug = slugify(base)[:50] or "report"
    return f"{base_slug}-{uuid.uuid4().hex[:8]}.{ext}"

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)