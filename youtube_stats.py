# YouTube Kanal İstatistikleri Gösterici
# Bu script, belirttiğiniz YouTube kanalının aboneleri, izlenme sayısı, video sayısı ve yorum sayılarını sürekli olarak terminalde gösterir.

from googleapiclient.discovery import build  # Google API Client
import time
import os

# -------------------------- AYARLAR --------------------------
API_KEY = ""          # YouTube API anahtarınızı buraya yapıştırın
CHANNEL_ID = ""       # Kanalınızın ID'sini buraya yazın
UPDATE_INTERVAL = 10  # Verilerin güncellenme süresi (saniye)
# ------------------------------------------------------------

def get_channel_statistics():
    """
    YouTube API kullanarak kanal istatistiklerini alır.
    Döndürülen veriler: Aboneler, İzlenme Sayısı, Video Sayısı, Yorum Sayısı
    """
    youtube = build("youtube", "v3", developerKey=API_KEY)
    
    request = youtube.channels().list(
        part="statistics",
        id=CHANNEL_ID
    )
    
    response = request.execute()
    
    stats = response["items"][0]["statistics"]
    
    return {
        "Aboneler": stats.get("subscriberCount", "N/A"),
        "İzlenme Sayısı": stats.get("viewCount", "N/A"),
        "Video Sayısı": stats.get("videoCount", "N/A"),
        "Yorumlar": stats.get("commentCount", "N/A"),
    }

def display_statistics():
    """
    Kanal istatistiklerini sürekli olarak terminalde gösterir.
    Her UPDATE_INTERVAL saniyede bir verileri günceller.
    """
    while True:
        stats = get_channel_statistics()
        
        # Terminali temizle (Windows için 'cls', diğer sistemler için 'clear')
        os.system('cls' if os.name == 'nt' else 'clear')
        
        # Kanal istatistiklerini yazdır
        print("=== YouTube Kanal İstatistikleri ===")
        for key, value in stats.items():
            print(f"{key}: {value}")
        print(f"\nVeriler her {UPDATE_INTERVAL} saniyede bir güncelleniyor...")
        
        time.sleep(UPDATE_INTERVAL)

if __name__ == "__main__":
    display_statistics()
