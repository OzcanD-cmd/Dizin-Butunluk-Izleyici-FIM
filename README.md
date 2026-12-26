# Dizin Bütünlük İzleyici (FIM)

Bu proje, Siber Saldırı ve Savunma Yöntemleri dersi kapsamında Python 3 kullanılarak geliştirilmiştir.

## Projenin Amacı

Belirtilen bir dizindeki dosyaların bütünlüğünü SHA-256 algoritması kullanarak kontrol etmek ve dosyalarda meydana gelen değişiklikleri tespit etmektir.

Program üç farklı durumu tespit eder.

- Yeni eklenen dosyalar
- İçeriği değiştirilen dosyalar
- Silinen dosyalar

## Kullanılan Teknolojiler

- Python 3
- Kali Linux
- SHA-256

## Kullanılan Kütüphaneler

| Kütüphane | Kullanım Amacı |
|---|---|
| os | Dosya ve dizin işlemleri |
| hashlib | SHA-256 hash değerlerinin hesaplanması |
| json | Verilerin kaydedilmesi ve okunması |

Tüm kütüphaneler Python standart kütüphanesinde bulunmaktadır. Ek paket kurulumu gerekmemektedir.

## Çalışma Mantığı

1. Kullanıcıdan izlenecek klasörün yolu alınır.
2. Klasör ve alt klasörlerdeki dosyalar taranır.
3. Her normal dosyanın SHA-256 hash değeri hesaplanır.
4. İlk çalıştırmada hash değerleri baseline.json dosyasına kaydedilir.
5. Sonraki çalıştırmalarda güncel değerler ilk taramadaki değerlerle karşılaştırılır.
6. Eklenen, değiştirilen ve silinen dosyalar belirlenir.
7. Tespit edilen bulgular önem dereceleri ve önerileriyle birlikte rapor.json dosyasına kaydedilir.

## Programın Çalıştırılması

Kali Linux terminalinde fim.py dosyasının bulunduğu dizine geçilir.

İzlenecek klasör oluşturulur ve içerisine test dosyaları eklenir.

```bash
mkdir izlenen_klasor
```

Program çalıştırılır.

```bash
python3 fim.py
```

Program klasör yolunu istediğinde aşağıdaki değer girilir.

```text
izlenen_klasor
```

İlk çalıştırmada baseline.json dosyası oluşturulur.

Test dosyalarında değişiklik yapıldıktan sonra program aynı klasör için tekrar çalıştırılır.

Oluşturulan rapor aşağıdaki komutla görüntülenebilir.

```bash
cat rapor.json
```

## Bulgu Önem Dereceleri

| Dosya Durumu | Severity | Öneri |
|---|---|---|
| Eklendi | Low | Dosyanın kaynağını kontrol edin. |
| Değiştirildi | Medium | İçerik değişikliğinin onaylı olduğunu doğrulayın. |
| Silindi | High | Silme işlemini araştırın ve yedekleri kontrol edin. |

## Kişiselleştirilmiş Eşik Değeri

Genel risk seviyesinin belirlenmesi için öğrenci numarasının son iki hanesi kullanılmıştır.

```python
ESIK = int(OGRENCI_NO[-2:]) % 5 + 2
```

Son iki hane 48 olduğu için eşik değeri aşağıdaki şekilde hesaplanmıştır.

```text
48 % 5 + 2 = 5
```

| Toplam Bulgu Sayısı | Genel Risk Seviyesi |
|---|---|
| 0 | Low |
| 1-4 | Medium |
| 5 ve üzeri | Critical |

## Test Ortamı ve Sonuçları

Testler UTM üzerinde çalışan izole Kali Linux ortamında gerçekleştirilmiştir.

İlk taramada 13 test dosyasının SHA-256 hash değerleri kaydedilmiştir. Ardından bir dosya eklenmiş, bir dosyanın içeriği değiştirilmiş ve bir dosya izlenen klasörden çıkarılmıştır.

| Dosya Adı | Tespit Edilen Durum | Severity |
|---|---|---|
| yeni_48.txt | Eklendi | Low |
| dosya_48_01.txt | Değiştirildi | Medium |
| dosya_48_02.txt | Silindi | High |

- Toplam bulgu sayısı: 3
- Eşik değeri: 5
- Genel risk seviyesi: Medium

Program yapılan üç değişikliği de başarıyla tespit etmiştir. Toplam bulgu sayısı eşik değerinin altında olduğu için genel risk seviyesi Medium olarak belirlenmiştir.

## Proje Dosyaları

| Dosya | Açıklama |
|---|---|
| fim.py | Python kaynak kodu |
| rapor.json | Test sonucunda oluşturulan örnek JSON raporu |
| README.md | Proje dokümantasyonu |

baseline.json dosyası programın ilk çalıştırılmasında otomatik olarak oluşturulur.

## Siber Güvenlikte Kullanım Alanı

Dosya bütünlük izleme araçları, SOC ve mavi takım ekipleri tarafından kritik dosyalarda meydana gelen yetkisiz değişikliklerin tespit edilmesine yardımcı olmak amacıyla kullanılabilir.

Bu uygulama her çalıştırıldığında tarama gerçekleştirir ve sonuçları ilk taramayla karşılaştırır.

## Geliştirici

Özcan Dirik

Siber Saldırı ve Savunma Yöntemleri – Final Projesi

Proje No: 25
