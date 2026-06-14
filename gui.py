import os
import sys
import threading
import time
import socket
import webview

# PyInstaller paketleme desteği: Geçici klasördeki statik/template dosyalarını bulmak için
def get_resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

# Flask sunucusunu ve şablon yollarını içe aktarmadan önce Flask'a template/static klasörlerini belirtelim
from flask import Flask
from app import app, get_local_ip

# PNG logoyu ICO formatına dönüştürme fonksiyonu (PyInstaller exe simgesi ve uygulama için)
def generate_ico():
    try:
        png_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static', 'images', 'school_logo.png')
        ico_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static', 'images', 'school_logo.ico')
        
        if os.path.exists(png_path) and not os.path.exists(ico_path):
            from PIL import Image
            img = Image.open(png_path)
            img.save(ico_path, format='ICO', sizes=[(256, 256), (128, 128), (64, 64), (32, 32), (16, 16)])
            print("Okul logosu başarıyla .ico formatına dönüştürüldü.")
    except Exception as e:
        print(f"ICO dönüştürme hatası: {e}")

# Flask sunucusunu başlatan thread fonksiyonu
def start_flask():
    # Flask uygulamasının tüm ağda (0.0.0.0) çalışmasını sağlıyoruz ki diğer PC'ler de bağlanabilsin
    app.run(host='0.0.0.0', port=5892, debug=False, use_reloader=False)

# JavaScript API Sınıfı (Masaüstü penceresinden normal tarayıcıya yönlendirme yapmak için)
class Api:
    def open_in_browser(self, url):
        """Belirtilen URL'yi bilgisayarın varsayılan tarayıcısında (Chrome, Edge vb.) açar."""
        import webbrowser
        try:
            webbrowser.open(url)
            return True
        except Exception as e:
            print(f"Tarayıcı açma hatası: {e}")
            return False

if __name__ == '__main__':
    # Logoyu dönüştür
    generate_ico()
    
    # Flask sunucusunu arka planda (Daemon Thread olarak) başlat
    flask_thread = threading.Thread(target=start_flask)
    flask_thread.daemon = True
    flask_thread.start()
    
    # Sunucunun başlaması için kısa bir süre bekle
    time.sleep(1.2)
    
    local_ip = get_local_ip()
    print("\n" + "="*55)
    print(" İRFAN BİLEYDİ MTAL DESKTOP UYGULAMASI BAŞLATILDI")
    print("="*55)
    print(f" * Masaüstü Penceresi: Aktif")
    print(f" * Okul Ekranı PC'si (LAN Bağlantısı): http://{local_ip}:5892")
    print("="*55 + "\n")
    
    # PyWebview Penceresini Oluştur
    # Not: Windows'ta yerleşik Microsoft Edge WebView2 motorunu (Chromium tabanlı) kullanır.
    # Google Chrome tarayıcısından bağımsız, kendi izole penceresinde çalışır.
    window = webview.create_window(
        title='İrfan Bileydi MTAL Ders Çizelgesi ve Zil Sistemi',
        url='http://127.0.0.1:5892/',
        width=1280,
        height=800,
        min_size=(1024, 768),
        background_color='#050505',
        js_api=Api()
    )
    
    # Uygulamayı başlat
    webview.start()
