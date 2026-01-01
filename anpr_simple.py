# -*- coding: utf-8 -*-
"""
ANPR Basit Test - Sadece YOLO ile Plaka Tespiti
(EasyOCR internet bağlantısı gerektirdiği için OCR devre dışı)
"""

import cv2
import matplotlib.pyplot as plt
from ultralytics import YOLO
import os
import glob

# --- Ayarlar ---
MODEL_PATH = "best.pt"
IMAGES_FOLDER = "images"

# --- Model Yükle ---
print("🔄 YOLO modeli yükleniyor...")
model = YOLO(MODEL_PATH)
print("✅ Model yüklendi!")

def detect_plate(image_path):
    """Görüntüdeki plakaları tespit et"""
    print(f"\n📷 İşleniyor: {os.path.basename(image_path)}")
    print("-" * 40)
    
    img = cv2.imread(image_path)
    if img is None:
        print(f"❌ Görsel okunamadı: {image_path}")
        return None, []
    
    # YOLO ile plaka tespit et
    results = model(img, verbose=False)
    
    plates_found = []
    
    for result in results:
        for box in result.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            confidence = float(box.conf[0])
            
            plates_found.append({
                'confidence': confidence,
                'bbox': (x1, y1, x2, y2)
            })
            
            print(f"🚗 Plaka Bulundu! Güven: %{confidence*100:.1f}")
            
            # Görsel üzerine çiz
            cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 3)
            cv2.putText(img, f"Plaka %{confidence*100:.0f}", (x1, y1 - 15), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
    
    if not plates_found:
        print("❌ Plaka tespit edilemedi!")
    
    return img, plates_found

def show_result(img, title="Sonuç"):
    """Sonucu göster"""
    plt.figure(figsize=(12, 8))
    plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    plt.title(title, fontsize=14)
    plt.axis('off')
    plt.tight_layout()
    plt.show()

def process_all_images():
    """images klasöründeki tüm görselleri işle"""
    extensions = ['*.jpg', '*.jpeg', '*.png', '*.webp', '*.bmp']
    
    all_images = []
    for ext in extensions:
        all_images.extend(glob.glob(os.path.join(IMAGES_FOLDER, ext)))
    
    if not all_images:
        print(f"❌ '{IMAGES_FOLDER}' klasöründe görsel bulunamadı!")
        return
    
    print(f"📁 {len(all_images)} adet görsel bulundu.\n")
    
    for img_path in all_images:
        result_img, plates = detect_plate(img_path)
        if result_img is not None:
            title = f"{len(plates)} plaka bulundu" if plates else "Plaka Bulunamadı"
            show_result(result_img, title)

# --- Ana Program ---
if __name__ == "__main__":
    print("=" * 50)
    print("   🚗 ANPR - Plaka Tespit (Basit Test)")
    print("   (OCR devre dışı - internet gerektirir)")
    print("=" * 50)
    
    process_all_images()
    
    print("\n✅ Test tamamlandı!")
