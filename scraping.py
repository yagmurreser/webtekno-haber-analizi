import requests
from bs4 import BeautifulSoup
import pandas as pd

# Webtekno URL
url = "https://www.webtekno.com/"

# Tarayıcı gibi davranmak için
headers = {
    "User-Agent": "Mozilla/5.0"
}

# Siteye istek gönder
response = requests.get(url, headers=headers)

print("Durum Kodu:", response.status_code)

# HTML parse et
soup = BeautifulSoup(response.text, "html.parser")

haberler = []

# Tüm a taglarını bul
kartlar = soup.find_all("a")

for kart in kartlar:
    baslik = kart.find("h3")

    if baslik:
        title = baslik.text.strip()

        link = kart.get("href")

        haberler.append({
            "Haber Başlığı": title,
            "Link": link
        })

# DataFrame oluştur
df = pd.DataFrame(haberler)

# Tekrar edenleri sil
df.drop_duplicates(inplace=True)

# CSV kaydet
df.to_csv(
    "webtekno_haberler.csv",
    index=False,
    encoding="utf-8-sig"
)

print(df.head())
print(f"\nToplam {len(df)} haber çekildi.")