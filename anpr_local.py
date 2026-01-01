# -*- coding: utf-8 -*-
"""
ANPR (Automatic Number Plate Recognition) - Lokal Versiyon
Plaka tespiti ve okuma için YOLOv8 + EasyOCR kullanılıyor.
"""

import cv2
import numpy as np
import matplotlib.pyplot as plt
from ultralytics import YOLO
import easyocr
import os
import glob

# --- Ayarlar ---
MODEL_PATH = "best.pt"  # Eğitilmiş plaka tespit modeli
IMAGES_FOLDER = "images"  # Test fotoğrafları klasörü

# --- 1. Modelleri Yükle ---
print("🔄 Modeller yükleniyor...")
model = YOLO(MODEL_PATH)
reader = easyocr.Reader(['tr', 'en'], gpu=False, download_enabled=False)  # Modeller zaten indirildi
print("✅ Modeller yüklendi!")

def process_plate(plate_crop):
    """Plaka görüntüsünü iyileştir ve OCR ile oku"""
    # Gri yap
    gray = cv2.cvtColor(plate_crop, cv2.COLOR_BGR2GRAY)
    
    # Büyüt (3x) - Harfler netleşir
    gray = cv2.resize(gray, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC)
    
    # Gürültü temizle ve keskinleştir
    gray = cv2.GaussianBlur(gray, (5, 5), 0)
    _, gray = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    
    # OCR ile oku - sadece harf ve rakam
    ocr_results = reader.readtext(gray, allowlist='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ')
    
    full_text = ""
    for (bbox, text, prob) in ocr_results:
        if prob > 0.15:
            full_text += text + " "
    
    return full_text.strip(), gray

def detect_plate(image_path):
    """Görüntüdeki plakaları tespit et ve oku"""
    print(f"\n📷 İşleniyor: {os.path.basename(image_path)}")
    print("-" * 40)
    
    # Görseli oku
    img = cv2.imread(image_path)
    if img is None:
        print(f"❌ Görsel okunamadı: {image_path}")
        return None
    
    # YOLO ile plaka tespit et
    results = model(img, verbose=False)
    
    plates_found = []
    
    for result in results:
        for box in result.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            confidence = float(box.conf[0])
            
            # Plaka bölgesini kes
            plate_crop = img[y1:y2, x1:x2]
            
            # OCR ile plakayı oku
            plate_text, processed_img = process_plate(plate_crop)
            
            if plate_text:
                plates_found.append({
                    'text': plate_text,
                    'confidence': confidence,
                    'bbox': (x1, y1, x2, y2)
                })
                
                print(f"🚗 Plaka Bulundu!")
                print(f"   📝 Metin: {plate_text}")
                print(f"   📊 Tespit Güveni: %{confidence*100:.1f}")
                
                # Görsel üzerine çiz
                cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 3)
                cv2.putText(img, plate_text, (x1, y1 - 15), 
                           cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)
    
    if not plates_found:
        print("❌ Plaka tespit edilemedi!")
    
    return img, plates_found

def show_result(img, title="Sonuç"):
    """Sonucu matplotlib ile göster"""
    plt.figure(figsize=(12, 8))
    plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    plt.title(title, fontsize=14)
    plt.axis('off')
    plt.tight_layout()
    plt.show()

def process_single_image(image_path):
    """Tek bir görsel işle ve göster"""
    result_img, plates = detect_plate(image_path)
    if result_img is not None:
        title = f"Bulunan Plakalar: {', '.join([p['text'] for p in plates])}" if plates else "Plaka Bulunamadı"
        show_result(result_img, title)
    return plates

def process_all_images():
    """images klasöründeki tüm görselleri işle"""
    # Desteklenen formatlar
    extensions = ['*.jpg', '*.jpeg', '*.png', '*.webp', '*.bmp']
    
    all_images = []
    for ext in extensions:
        all_images.extend(glob.glob(os.path.join(IMAGES_FOLDER, ext)))
    
    if not all_images:
        print(f"❌ '{IMAGES_FOLDER}' klasöründe görsel bulunamadı!")
        return
    
    print(f"📁 {len(all_images)} adet görsel bulundu.\n")
    
    for img_path in all_images:
        process_single_image(img_path)
        print()

# --- Ana Program ---
if __name__ == "__main__":
    print("=" * 50)
    print("   🚗 ANPR - Otomatik Plaka Tanıma Sistemi")
    print("=" * 50)
    
    print("\nSeçenekler:")
    print("1. Tüm görselleri işle (images klasörü)")
    print("2. Tek görsel işle")
    
    choice = input("\nSeçiminiz (1/2): ").strip()
    
    if choice == "1":
        process_all_images()
    elif choice == "2":
        path = input("Görsel yolunu girin: ").strip()
        if os.path.exists(path):
            process_single_image(path)
        else:
            print(f"❌ Dosya bulunamadı: {path}")
    else:
        print("Geçersiz seçim. Varsayılan olarak tüm görseller işleniyor...")
        process_all_images()
    
    print("\n✅ İşlem tamamlandı!")
