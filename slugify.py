"""
Slugify CLI
============
Metinleri (dosya adları, blog başlıkları, vb.) URL-uyumlu "slug"
formatına çeviren araç. Türkçe karakterleri doğru şekilde ASCII
karşılıklarına çevirir. Tek metin veya toplu dosya adı yeniden
adlandırma modunu destekler.

Kullanım:
    python slugify.py "Merhaba Dünya! Bu Bir Test"
    python slugify.py --file-rename ./klasör              # Klasördeki dosyaları yeniden adlandır
    python slugify.py --file-rename ./klasör --dry-run      # Önce önizleme
    python slugify.py "Başlık" --separator "_"
"""

import argparse
import re
import sys
import unicodedata
from pathlib import Path

# Türkçe karaktere özel eşleme — Python'ın standart unicodedata
# normalleştirmesi bazı Türkçe karakterleri (özellikle ı, ğ, ş) doğru
# şekilde ASCII'ye çevirmez, bu yüzden önce manuel eşleme uyguluyoruz.
TURKISH_CHAR_MAP = {
    "ç": "c", "Ç": "c", "ğ": "g", "Ğ": "g", "ı": "i", "I": "i",
    "İ": "i", "ö": "o", "Ö": "o", "ş": "s", "Ş": "s", "ü": "u", "Ü": "u",
}


def slugify(text: str, separator: str = "-", lowercase: bool = True) -> str:
    for turkish_char, ascii_char in TURKISH_CHAR_MAP.items():
        text = text.replace(turkish_char, ascii_char)

    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c))

    if lowercase:
        text = text.lower()

    text = re.sub(r"[^a-zA-Z0-9]+", separator, text)

    text = re.sub(f"{re.escape(separator)}+", separator, text)
    text = text.strip(separator)

    return text


def slugify_filename(filename: str, separator: str = "-") -> str:
    """Bir dosya adını slugify ederken, dosya uzantısını korur."""
    path = Path(filename)
    stem = path.stem
    suffix = path.suffix
    return slugify(stem, separator) + suffix.lower()


def rename_files_in_directory(directory: Path, separator: str, dry_run: bool):
    files = [p for p in directory.iterdir() if p.is_file()]

    if not files:
        print(f"'{directory}' içinde dosya bulunamadı.")
        return

    renamed_count = 0
    for path in sorted(files):
        new_name = slugify_filename(path.name, separator)

        if new_name == path.name:
            continue

        new_path = path.parent / new_name

        if new_path.exists() and new_path != path:
            print(f"  ⚠ Atlandı: '{path.name}' -> '{new_name}' (hedef zaten var)")
            continue

        action = "Yapılacak" if dry_run else "Yapıldı"
        print(f"  {action}: '{path.name}' -> '{new_name}'")

        if not dry_run:
            path.rename(new_path)

        renamed_count += 1

    suffix = " (--dry-run: hiçbir dosya gerçekten yeniden adlandırılmadı)" if dry_run else ""
    print(f"\n{renamed_count} dosya {'yeniden adlandırılacak' if dry_run else 'yeniden adlandırıldı'}.{suffix}")


def main():
    parser = argparse.ArgumentParser(description="Metinleri URL-uyumlu slug formatına çevirir")
    parser.add_argument("text", nargs="?", help="Slugify edilecek metin")
    parser.add_argument("--separator", default="-", help="Kelime ayracı (varsayılan: '-')")
    parser.add_argument("--no-lowercase", action="store_true", help="Küçük harfe çevirme, büyük/küçük harfi koru")
    parser.add_argument("--file-rename", metavar="KLASÖR", help="Belirtilen klasördeki dosyaları toplu yeniden adlandır")
    parser.add_argument("--dry-run", action="store_true", help="Dosya yeniden adlandırmada sadece önizleme göster")
    args = parser.parse_args()

    if args.file_rename:
        directory = Path(args.file_rename)
        if not directory.is_dir():
            print(f"Hata: '{args.file_rename}' bir klasör değil.")
            sys.exit(1)
        rename_files_in_directory(directory, args.separator, args.dry_run)
    elif args.text:
        result = slugify(args.text, args.separator, lowercase=not args.no_lowercase)
        print(result)
    else:
        print("Hata: Bir metin belirtmelisiniz veya --file-rename kullanmalısınız.")
        sys.exit(1)


if __name__ == "__main__":
    main()
