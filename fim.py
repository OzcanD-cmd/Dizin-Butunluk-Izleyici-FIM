import os
import hashlib
import json

OGRENCI_NO = "250401048"
ESIK = int(OGRENCI_NO[-2:]) % 5 + 2

def sha256_hesapla(yol):
    ozet = hashlib.sha256()
    with open(yol, "rb") as dosya:
        parca = dosya.read(65536)
        while parca:
            ozet.update(parca)
            parca = dosya.read(65536)
    return ozet.hexdigest()

def tarama_hatasi(hata):
    raise hata

def tara(klasor):
    kayit = {}
    for dizin, altlar, dosyalar in os.walk(klasor, onerror=tarama_hatasi):
        for ad in dosyalar:
            yol = os.path.join(dizin, ad)
            if os.path.islink(yol) or not os.path.isfile(yol):
                continue
            isim = os.path.relpath(yol, klasor)
            kayit[isim] = sha256_hesapla(yol)
    return kayit

def bulgu(isim, durum):
    if durum == "Eklendi":
        seviye = "Low"
        oneri = "Dosyanın kaynağını kontrol edin."
    elif durum == "Değiştirildi":
        seviye = "Medium"
        oneri = "İçerik değişikliğinin onaylı olduğunu doğrulayın."
    else:
        seviye = "High"
        oneri = "Silme işlemini araştırın ve yedekleri kontrol edin."
    return {"dosya": isim, "durum": durum, "severity": seviye, "öneri": oneri}

def karsilastir(eski, yeni):
    bulgular = []
    for isim in yeni:
        if isim not in eski:
            bulgular.append(bulgu(isim, "Eklendi"))
        elif eski[isim] != yeni[isim]:
            bulgular.append(bulgu(isim, "Değiştirildi"))
    for isim in eski:
        if isim not in yeni:
            bulgular.append(bulgu(isim, "Silindi"))
    return bulgular

def genel_durum(bulgular):
    if len(bulgular) >= ESIK:
        return {"severity": "Critical", "öneri": "Çok sayıda değişiklik var; olay müdahalesini başlatın."}
    if len(bulgular) > 0:
        return {"severity": "Medium", "öneri": "Bulguları tek tek inceleyin."}
    return {"severity": "Low", "öneri": "Değişiklik yok; düzenli izlemeye devam edin."}

def kaydet(ad, veri):
    if os.path.islink(ad):
        raise ValueError("Çıktı dosyası bir bağlantı olamaz.")
    with open(ad, "w", encoding="utf-8") as dosya:
        json.dump(veri, dosya, ensure_ascii=False, indent=4)

def main():
    klasor = os.path.realpath(input("İzlenecek klasör: "))
    if not os.path.isdir(klasor):
        raise ValueError("Klasör bulunamadı.")
    if os.path.commonpath([klasor, os.getcwd()]) == klasor:
        raise ValueError("Programı izlenen klasörün dışından çalıştırın.")

    yeni = tara(klasor)
    if not os.path.exists("baseline.json"):
        kaydet("baseline.json", {"klasor": klasor, "dosyalar": yeni})
        print(len(yeni), "dosyanın SHA256 değeri baseline.json dosyasına kaydedildi.")
        return

    with open("baseline.json", encoding="utf-8") as dosya:
        temel = json.load(dosya)
    if temel["klasor"] != klasor:
        raise ValueError("Referans başka bir klasöre ait.")
    if not isinstance(temel["dosyalar"], dict):
        raise ValueError("Referans dosyası geçersiz.")
    bulgular = karsilastir(temel["dosyalar"], yeni)
    genel = genel_durum(bulgular)
    kaydet("rapor.json", {"ogrenci_no": OGRENCI_NO, "esik": ESIK, "genel_durum": genel, "toplam_bulgu": len(bulgular), "bulgular": bulgular})
    for kayit in bulgular:
        print(kayit["durum"], kayit["dosya"], kayit["severity"])
    print(len(bulgular), "bulgu rapor.json dosyasına kaydedildi.")
    print("Genel durum:", genel["severity"])

try:
    main()
except (OSError, ValueError, KeyError, TypeError) as hata:
    raise SystemExit(f"Hata: {hata}")
