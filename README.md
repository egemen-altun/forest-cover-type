# Forest Cover Type Prediction (Kaggle)

Kaggle'daki "Forest Cover Type Prediction" yarışması için basit bir çözüm. Yükseklik, eğim, yola ve suya uzaklık gibi haritadan çıkan özelliklerle bir arazi parçasındaki orman türünü (7 sınıf) tahmin ediyor.

## Yöntem
- İki basit ek özellik ekledim: suya toplam mesafe ve yükseklik ile dikey mesafe farkı.
- Random Forest (300 ağaç) kullandım.

## Sonuç
- Kendi doğrulamam (verinin %20'si): doğruluk ~0.86
- Kaggle skoru: 0.75452 (doğruluk)

Kaggle'da test seti eğitim setinden çok daha büyük ve dağılımı farklı olduğu için skor doğrulamadan düşük çıktı. Yarışma bitmiş, geç gönderim olarak yaptım.

## Çalıştırma
Veriyi [yarışma sayfasından](https://www.kaggle.com/competitions/forest-cover-type-prediction/data) indirip `data/` klasörüne koy, sonra:

```
pip install pandas scikit-learn
python train.py
```

Tahmin dosyası 5 MB olduğu için repoda zip halinde duruyor (`submission.csv.zip`).
