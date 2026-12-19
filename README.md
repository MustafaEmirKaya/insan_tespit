# İnsan Poz Tespiti (OpenCV & MediaPipe)

OpenCV ve güncel MediaPipe Tasks API (`PoseLandmarker`) kullanarak videoda insan poz/eklem noktalarını tespit eden, iskelet bağlantılarını çizen ve FPS değerini ekranda gösteren Python uygulaması.

## Özellikler

- `mediapipe.tasks.vision.PoseLandmarker` ile gerçek zamanlı poz ve eklem noktası tespiti
- Tespit edilen iskelet bağlantılarının görüntü üzerine çizilmesi
- `13` numaralı eklem noktasının (sol dirsek) mavi daire ile vurgulanması
- Eklem koordinatlarının terminale yazdırılması
- Anlık FPS hesaplama ve ekranda gösterme
- `q` tuşu ile güvenli çıkış

## Gereksinimler

Python kurulu olmalıdır. Gerekli kütüphaneleri yüklemek için:

```bash
pip install opencv-python mediapipe
```

## Kurulum ve Çalıştırma

1. Depoyu klonlayın:
   ```bash
   git clone https://github.com/MustafaEmirKaya/insan_tespit
   cd insan_tespit
   ```

2. Test etmek istediğiniz video dosyasını proje klasörüne `video3.mp4` adıyla ekleyin.

3. Uygulamayı çalıştırın:
   ```bash
   python tespit.py
   ```

> **Not:** Video yerine webcam kullanmak için `tespit.py` dosyasındaki `cap = cv2.VideoCapture("video3.mp4")` satırını yorum satırı yapıp `# cap = cv2.VideoCapture(0)` satırını aktif edebilirsiniz.

## Kontroller

- **`q`**: Pencereyi kapatır ve uygulamadan çıkar.
