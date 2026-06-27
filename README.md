# 🔗 Slugify CLI

Metinleri (dosya adları, blog başlıkları, vb.) URL-uyumlu "slug"
formatına çeviren araç. **Türkçe karakterleri doğru şekilde** ASCII
karşılıklarına çevirir (ı, ğ, ş, ö, ü, ç ve büyük/küçük harf
varyasyonları dahil).

## Özellikler

- 🌍 Tam Türkçe karakter desteği (ç, ğ, ı, ö, ş, ü ve büyük harfleri)
- 📝 Tek metin slugify etme
- 📁 **Toplu dosya yeniden adlandırma** modu (dosya uzantısı korunur)
- 🔍 `--dry-run` ile önce ne olacağını görme
- ⚙️ Özelleştirilebilir ayraç karakteri
- 🛡️ Hedef dosya adı zaten varsa yeniden adlandırmayı güvenle atlama
  (üzerine yazmaz)

## Kurulum

Sadece Python standart kütüphanesi kullanılır, kurulum gerekmez.

## Kullanım

```bash
# Metin slugify etme
python slugify.py "Merhaba Dünya! Bu Bir Test"
# çıktı: merhaba-dunya-bu-bir-test

python slugify.py "İstanbul'da Güzel Bir Gün"
# çıktı: istanbul-da-guzel-bir-gun

# Özel ayraç
python slugify.py "Test Başlığı" --separator "_"
# çıktı: test_basligi

# Klasördeki dosyaları toplu yeniden adlandır
python slugify.py --file-rename ./fotograflar --dry-run   # önce önizle
python slugify.py --file-rename ./fotograflar              # gerçekten yeniden adlandır
```

| Parametre | Açıklama | Varsayılan |
|---|---|---|
| `text` | Slugify edilecek metin | — |
| `--separator` | Kelime ayracı | `-` |
| `--no-lowercase` | Büyük/küçük harfi koru | kapalı (küçük harfe çevirir) |
| `--file-rename` | Klasördeki dosyaları toplu yeniden adlandır | — |
| `--dry-run` | Sadece önizleme göster | kapalı |

## Örnek: dosya yeniden adlandırma

```bash
$ python slugify.py --file-rename ./fotograflar --dry-run
  Yapılacak: 'Tatil Fotoğrafları 2024.JPG' -> 'tatil-fotograflari-2024.jpg'
  Yapılacak: 'Önemli Belge!!.PDF' -> 'onemli-belge.pdf'
  Yapılacak: 'İstanbul Gezisi - Notlar.docx' -> 'istanbul-gezisi-notlar.docx'

3 dosya yeniden adlandırılacak. (--dry-run: hiçbir dosya gerçekten yeniden adlandırılmadı)
```

Dosya uzantıları her zaman korunur ve küçük harfe çevrilir (`.JPG` →
`.jpg`).

## Lisans

MIT


---

> Made in [discord.gg/codeshare](https://discord.gg/codeshare) · [astra-dev.com.tr](https://astra-dev.com.tr)
