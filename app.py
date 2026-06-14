import os
import sys
import json
import socket
from flask import Flask, render_template, jsonify, request

# PyInstaller paketleme desteği: Şablon ve statik dosyaların geçici klasörden yüklenmesi
if hasattr(sys, '_MEIPASS'):
    template_dir = os.path.join(sys._MEIPASS, 'templates')
    static_dir = os.path.join(sys._MEIPASS, 'static')
    app = Flask(__name__, template_folder=template_dir, static_folder=static_dir)
    # Veri dosyasını (.exe'nin yanına) kaydetmek için exe dizinini bul
    BASE_DIR = os.path.dirname(sys.executable)
else:
    app = Flask(__name__)
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Veri dosyasının yolu
DATA_FILE = os.path.join(BASE_DIR, 'program.json')

# Varsayılan program
DEFAULT_PROGRAM = [
    {"ad": "1. Ders", "bas": "08:30", "bit": "09:10"},
    {"ad": "1. Ten.", "bas": "09:10", "bit": "09:20"},
    {"ad": "2. Ders", "bas": "09:20", "bit": "10:00"},
    {"ad": "2. Ten.", "bas": "10:00", "bit": "10:10"},
    {"ad": "3. Ders", "bas": "10:10", "bit": "10:50"},
    {"ad": "3. Ten.", "bas": "10:50", "bit": "11:00"},
    {"ad": "4. Ders", "bas": "11:00", "bit": "11:40"},
    {"ad": "4. Ten.", "bas": "11:40", "bit": "11:50"},
    {"ad": "5. Ders", "bas": "11:50", "bit": "12:30"},
    {"ad": "Öğle Arası", "bas": "12:30", "bit": "13:15"},
    {"ad": "6. Ders", "bas": "13:15", "bit": "13:55"},
    {"ad": "5. Ten.", "bas": "13:55", "bit": "14:05"},
    {"ad": "7. Ders", "bas": "14:05", "bit": "14:45"},
    {"ad": "6. Ten.", "bas": "14:45", "bit": "14:55"},
    {"ad": "8. Ders", "bas": "14:55", "bit": "15:35"},
    {"ad": "7. Ten.", "bas": "15:35", "bit": "15:45"},
    {"ad": "9. Ders", "bas": "15:45", "bit": "16:25"}
]

def load_program():
    """Program.json dosyasından ders programını yükler, yoksa varsayılanı döner."""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Hata: program.json okunamadı ({e}). Varsayılan yüklenecek.")
    
    # Dosya yoksa veya bozuksa varsayılanı kaydet ve dön
    save_program(DEFAULT_PROGRAM)
    return DEFAULT_PROGRAM

def save_program(data):
    """Ders programını program.json dosyasına kaydeder."""
    try:
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"Hata: program.json kaydedilemedi ({e})")
        return False

def get_local_ip():
    """Bilgisayarın yerel ağ IP adresini bulur."""
    try:
        # Geçici bir soket açarak dışarıya bağlanıp yerel IP'yi öğreniriz
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
        return local_ip
    except Exception:
        return "127.0.0.1"

@app.route('/')
def index():
    """Ana ders çizelgesi sayfasını gösterir."""
    return render_template('index.html')

@app.route('/api/program', methods=['GET'])
def get_program():
    """Mevcut programı döner."""
    program_data = load_program()
    return jsonify(program_data)

@app.route('/api/program', methods=['POST'])
def update_program():
    """Programı günceller."""
    new_data = request.get_json()
    if not new_data or not isinstance(new_data, list):
        return jsonify({"status": "error", "message": "Geçersiz veri formatı"}), 400
    
    # Veri doğrulama adımları
    for item in new_data:
        if not all(k in item for k in ('ad', 'bas', 'bit')):
            return jsonify({"status": "error", "message": "Eksik alanlar var"}), 400
            
    if save_program(new_data):
        return jsonify({"status": "success", "message": "Program başarıyla güncellendi"})
    else:
        return jsonify({"status": "error", "message": "Dosyaya yazılamadı"}), 500

@app.route('/api/info', methods=['GET'])
def get_info():
    """Sunucunun IP adresini ve port bilgisini döner."""
    return jsonify({
        "local_ip": get_local_ip(),
        "port": 5892
    })

@app.after_request
def add_header(response):
    """Tarayıcı ve WebView2 önbelleklemesini tamamen kapatır."""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate, public, max-age=0"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    return response

if __name__ == '__main__':
    local_ip = get_local_ip()
    print("\n" + "="*55)
    print(" İRFAN BİLEYDİ MTAL DERS ÇİZELGESİ VE ZİL SİSTEMİ BAŞLATILDI")
    print("="*55)
    print(f" * Müdür Yardımcısı PC'si (Yönetim): http://localhost:5892")
    print(f" * Okul Ekranı PC'si (Bağlantı Adresi): http://{local_ip}:5892")
    print("="*55 + "\n")
    
    # Flask sunucusunu tüm ağ arayüzlerinde (0.0.0.0) ve 5892 portunda başlat
    app.run(host='0.0.0.0', port=5892, debug=False)
