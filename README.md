# s0d1a APK

## GitHub Actions ile APK Derleme

1. **GitHub'da repo oluştur** (https://github.com/new)

2. **Projeyi pushla:**
```bash
cd C:\Users\Ahmet\Desktop\apk_project
git init
git add .
git commit -m "ilk commit"
git remote add origin https://github.com/KULLANICI_ADIN/s0d1a-apk.git
git branch -M main
git push -u origin main
```

3. **APK'yı indir:**
   - GitHub'da repo'na git
   - **Actions** sekmesine tıkla
   - "Build APK with Buildozer" workflow'unu seç
   - En son çalıştırmaya tıkla
   - En alttaki **Artifacts** bölümünden `s0d1a-apk.zip`i indir

4. **APK'yı düzenleme:**
   - APK'yı aç (ZIP olarak)
   - `assets/private/python/main.py` dosyasını düzenle
   - Tekrar imzala (apksigner veya Uber APK Signer ile)

## Manuel Derleme (Linux/Mac)

```bash
pip install buildozer cython
buildozer android debug
```
