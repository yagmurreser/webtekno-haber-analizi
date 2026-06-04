import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter
from wordcloud import WordCloud
import re

plt.rcParams["font.family"] = "Arial"

df = pd.read_csv("webtekno_haberler.csv")
df.dropna(inplace=True)
df.drop_duplicates(inplace=True)

df["Başlık Uzunluğu"] = df["Haber Başlığı"].apply(len)

tum_basliklar = " ".join(df["Haber Başlığı"]).lower()

# -------------------------------
# KATEGORİ / KONU SINIFLANDIRMA
# -------------------------------

konular = {
    "Yapay Zeka": ["yapay zeka", "ai", "chatgpt", "openai", "gemini", "robot"],
    "Mobil": ["telefon", "iphone", "android", "samsung", "xiaomi", "galaxy", "huawei"],
    "Oyun": ["oyun", "steam", "playstation", "xbox", "nintendo"],
    "Otomobil": ["otomobil", "araba", "tesla", "elektrikli", "ferrari"],
    "Donanım": ["işlemci", "ekran kartı", "nvidia", "amd", "ryzen", "intel"],
    "Yazılım / Uygulama": ["uygulama", "instagram", "whatsapp", "youtube", "netflix"]
}

def konu_bul(baslik):
    baslik = baslik.lower()
    for konu, kelimeler in konular.items():
        for kelime in kelimeler:
            if kelime in baslik:
                return konu
    return "Diğer"

df["Konu"] = df["Haber Başlığı"].apply(konu_bul)

konu_sayilari = df["Konu"].value_counts()

plt.figure(figsize=(10, 6))
plt.bar(konu_sayilari.index, konu_sayilari.values)
plt.title("Webtekno Haber Konu Dağılımı")
plt.xlabel("Konu")
plt.ylabel("Haber Sayısı")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("1_konu_dagilimi.png")
plt.show()

# -------------------------------
# MARKA ANALİZİ
# -------------------------------

markalar = [
    "apple", "samsung", "google", "microsoft", "tesla",
    "openai", "nvidia", "xiaomi", "huawei", "iphone",
    "instagram", "youtube", "netflix"
]

marka_sayilari = {}

for marka in markalar:
    sayi = tum_basliklar.count(marka)
    if sayi > 0:
        marka_sayilari[marka.capitalize()] = sayi

marka_df = pd.DataFrame(
    list(marka_sayilari.items()),
    columns=["Marka", "Sayı"]
).sort_values("Sayı", ascending=False)

plt.figure(figsize=(10, 6))
plt.bar(marka_df["Marka"], marka_df["Sayı"])
plt.title("Webtekno Haberlerinde Geçen Markalar")
plt.xlabel("Marka")
plt.ylabel("Geçme Sayısı")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("2_marka_analizi.png")
plt.show()

# -------------------------------
# YAPAY ZEKA TREND ANALİZİ
# -------------------------------

ai_kelimeleri = ["yapay zeka", "ai", "openai", "chatgpt", "gemini", "robot"]
ai_sayilari = {}

for kelime in ai_kelimeleri:
    ai_sayilari[kelime] = tum_basliklar.count(kelime)

plt.figure(figsize=(10, 6))
plt.bar(ai_sayilari.keys(), ai_sayilari.values())
plt.title("Yapay Zeka Odaklı Haber Analizi")
plt.xlabel("Anahtar Kelime")
plt.ylabel("Geçme Sayısı")
plt.tight_layout()
plt.savefig("3_yapay_zeka_analizi.png")
plt.show()

# -------------------------------
# BAŞLIK UZUNLUĞU ANALİZİ
# -------------------------------

plt.figure(figsize=(10, 6))
plt.hist(df["Başlık Uzunluğu"], bins=15)
plt.title("Haber Başlık Uzunluğu Dağılımı")
plt.xlabel("Karakter Sayısı")
plt.ylabel("Haber Sayısı")
plt.tight_layout()
plt.savefig("4_baslik_uzunlugu.png")
plt.show()

# -------------------------------


# --------------------------------
# KELİME ANALİZİ
# --------------------------------

import re
from collections import Counter

# Gereksiz kelimeler
stop_words = {
    "ve", "veya", "ile", "için", "bir", "bu", "şu", "o",
    "da", "de", "mi", "mı", "mu", "mü", "ne", "neden",
    "nasıl", "en", "çok", "daha", "gibi", "kadar",
    "olan", "olacak", "oldu", "var", "yok", "her",
    "tüm", "yeni", "ilk", "son", "işte", "şte",
    "nin", "nın", "nun", "nün", "nda", "nde",
    "ta", "te", "ki", "ya", "tl", "bin", "kat",
    "saat", "çıktı", "geldi", "geliyor",
    "duyuruldu", "açıklandı", "tanıtıldı",
    "incelemesi", "özellikleri", "sahip",
    "resmen", "ortaya", "fiyatı", "ücretsiz",
    "program", "liste", "listesi", "paylaşıldı",
    "göre", "kendi", "adım", "başladı",
    "haziran", "güncel", "fiyat", "indirim",
    "uygun"
}

# Metni birleştir
metin = " ".join(df["Haber Başlığı"].astype(str).str.lower())

# Temizleme
metin = re.sub(r"[^a-zçğıöşü\s]", " ", metin)

kelimeler = [
    kelime for kelime in metin.split()
    if kelime not in stop_words and len(kelime) > 2
]

# En sık geçen 10 kelime
kelime_sayilari = Counter(kelimeler).most_common(10)

kelimeler = [x[0] for x in kelime_sayilari]
sayilar = [x[1] for x in kelime_sayilari]

# Grafik
plt.figure(figsize=(10, 5))
plt.bar(kelimeler, sayilar)
plt.title("Webtekno Haberlerinde Öne Çıkan Kelimeler")
plt.xlabel("Kelime")
plt.ylabel("Frekans")
plt.xticks(rotation=30)

plt.tight_layout()
plt.savefig("5_kelime_analizi.png")
plt.show()

# -------------------------------
# WORDCLOUD
# -------------------------------




from wordcloud import WordCloud
import re

stop_words = {
    "ve", "veya", "ile", "için", "bir", "bu", "şu", "o",
    "da", "de", "mi", "mı", "mu", "mü", "ne", "neden", "nasıl",
    "en", "çok", "daha", "gibi", "kadar", "sonra", "önce",
    "olan", "olacak", "oldu", "var", "yok", "her", "tüm",
    "yeni", "ilk", "son", "artık", "işte", "şte",
    "nin", "nın", "nun", "nün", "nda", "nde", "dan", "den",
    "ta", "te", "ki", "ya", "tl", "bin", "kat", "saat",
    "çıkış", "çıktı", "geldi", "geliyor", "duyuruldu",
    "açıklandı", "tanıtıldı", "incelemesi", "özellikleri",
    "sahip", "resmen", "ortaya", "fiyatı", "ücretsiz",
    "program", "liste", "listesi", "paylaşıldı", "göre",
    "kendi", "adım", "başladı", "haziran", "güncel",
    "fiyat", "indirim", "uygun"
}

metin = " ".join(df["Haber Başlığı"].astype(str).str.lower())

# Noktalama ve özel karakterleri temizle
metin = re.sub(r"[^a-zçğıöşü\s]", " ", metin)

kelimeler = metin.split()

temiz_kelimeler = [
    kelime for kelime in kelimeler
    if kelime not in stop_words
    and len(kelime) > 2
]

temiz_metin = " ".join(temiz_kelimeler)

wordcloud = WordCloud(
    width=1400,
    height=700,
    background_color="white",
    collocations=False,
    min_font_size=10,
    max_words=80
).generate(temiz_metin)

plt.figure(figsize=(14, 7))
plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
plt.title("Webtekno Haber Kelime Bulutu")
plt.tight_layout()
plt.savefig("6_wordcloud.png")
plt.show()

# -------------------------------
# ANALİZ ÖZETİ
# -------------------------------

ortalama_baslik = round(df["Başlık Uzunluğu"].mean(), 2)
en_cok_konu = konu_sayilari.index[0]
en_cok_konu_sayi = konu_sayilari.values[0]

with open("analiz_ozeti.txt", "w", encoding="utf-8") as f:
    f.write("WEBTEKNO HABER ANALİZİ ÖZETİ\n")
    f.write("--------------------------------\n")
    f.write(f"Toplam haber sayısı: {len(df)}\n")
    f.write(f"Ortalama başlık uzunluğu: {ortalama_baslik}\n")
    f.write(f"En çok görülen konu: {en_cok_konu} ({en_cok_konu_sayi} haber)\n\n")

    f.write("Konu dağılımı:\n")
    f.write(str(konu_sayilari))
    f.write("\n\nMarka analizi:\n")
    f.write(str(marka_df))
    f.write("\n\nEn sık geçen kelimeler:\n")
    f.write(str(kelime_sayilari))

df.to_csv("webtekno_final_temiz_veri.csv", index=False, encoding="utf-8-sig")

print("Final analiz tamamlandı.")
print("Grafikler ve analiz_ozeti.txt oluşturuldu.")