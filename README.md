# CI/CD uygulaması · Hatalı parça oranı

Python programı, kontrol edilen parçaların yüzde kaçının hatalı olduğunu hesaplar.
Python 3.12 ve Git yeterli. Python paket kurulumu gerekmez.

## 1. Yerelde çalıştır

Windows'ta ZIP'i çıkar ve VS Code'da `ci-cd-uygulamasi` klasörünü aç.
Terminalde şunları çalıştır.

```powershell
python quality.py 200 3
python -m unittest -v
```

İlk komut `Hatalı parça oranı: %1.50` yazdırır. İkinci komutta altı test ve
`OK` görürsün. Windows'ta `python` çalışmazsa bu iki komutta `py` kullan.

## 2. GitHub Actions'ta ilk çalıştırma

GitHub.com'da boş bir depo oluştur. Depoya başlangıç dosyası ekleme.
VS Code terminalinde aşağıdaki komutları çalıştır. URL'yi kendi boş deponun
HTTPS adresiyle değiştir.

```powershell
git init -b main
git add .
git commit -m "CI ve teslimat akışı ekle"
git remote add origin https://github.com/KULLANICI_ADIN/ci-cd-uygulamasi.git
git push -u origin main
```

GitHub'da **Actions → CI ve CD → en son çalıştırma** yolunu izle.
`Python testleri` ve `Teslimat paketini hazırla` yeşil olmalı.
Çalıştırma özeti altındaki **Artifacts** bölümünden **kalite-araci** çıktısını
indir. GitHub indirmesini çıkarınca içindeki `kalite-araci.zip` paketini de çıkar.
Paketin içindeki `quality.py` dosyasının bulunduğu klasörde
`python quality.py 200 3` komutuyla teslimat paketini dene.

## 3. Bir hatanın nasıl yakalandığını gör

```powershell
git switch -c test-hatasi
```

`quality.py` dosyasında `* 100` ifadesini `* 10` yap ve kaydet.
Önce `python -m unittest -v` çalıştır, ardından değişikliği gönder.

```powershell
git add quality.py
git commit -m "Testin yakalayacağı örnek hata ekle"
git push -u origin test-hatasi
```

GitHub'da `test-hatasi` dalından `main` dalına bir pull request aç.
**Checks** sekmesinde `Python testleri` başarısız görünür. Örneğin
200 parçadan 3'ü hatalıysa test %1.50 bekler, hatalı formül %0.15 döndürür.
`package` işi pull request'te atlanır, çünkü yalnızca `main` dalına push
yapıldığında çalışacak şekilde ayarlandı.

`* 10` ifadesini tekrar `* 100` yap ve kaydet.

```powershell
git add quality.py
git commit -m "Yüzde hesabını düzelt"
git push
```

Aynı pull request'te kontrollerin tekrar çalışıp yeşile döndüğünü gör.
Başarısız kontrollerin birleştirmeyi de engellemesini istersen depo
ayarlarında `Python testleri` kontrolünü zorunlu kılman gerekir.

## Bu demoda CI ve CD hangi adımlarda?

- **CI (Continuous Integration)** · GitHub Actions, `main` dalına yapılan
  push'larda ve hedefi `main` olan pull request'lerde Python testlerini çalıştırır.
- **CD (Continuous Delivery)** · `main` dalına push yapıldığında testler
  başarılıysa çalıştırılabilir bir ZIP hazırlanır ve workflow çıktısı olarak
  saklanır. `needs: test`, paketleme işini başarılı teste bağlar.
  ZIP'i indirip denemek bu alıştırmanın manuel teslim adımıdır.
