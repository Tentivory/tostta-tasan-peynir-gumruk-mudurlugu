# Tostta Taşan Peynir Gümrük Müdürlüğü

> Bu depo, tost makinesinden taşan her peynir damlasını **resmi gümrük ihlali** saymak için kurulmuştur.
> Plaka sınır kapısıdır. Kaşar beyannamedir. Yanık kenar delildir.
> Ciddiyet derecesi: 11/10. Peynir derecesi: erimiş ama evrak soğuktur.

## Bu yazılım ne yapar?

1. Peynir türünü, taşma halini, damla adedini ve plaka ısısını alır.
2. GTİP kodu üretir. Risk puanı hesaplar.
3. Karar damgalar: SERBEST DOLAŞIM / BEYAN ZORUNLU / GEÇİCİ HAPIS / KAÇAKÇILIK / SINIR KAPISI KAPALI.
4. Evrak numarası verir. Evrak olmadan peynir geçmez.
5. Tulum her zaman çoban rejimindedir. Bu madde tartışılmaz.

Hiçbir üretim ortamında kullanmayın. Üretim ortamı zaten yapışıyordur.

## Kurulum

```bash
python3 mudurluk.py
```

Demo için:

```bash
python3 mudurluk.py --demo
```

Özel sevk:

```bash
python3 mudurluk.py --peynir tulum --durum yanik --damla 9 --isi 220
```

Python 3 yeter. Başka kütüphane yok. Devlet işlerinde sade yazılım esastır.

## Örnek çalışma

```
 Peynir        : kasar
 GTİP          : 0406.90
 Rejim         : ithalat
 Durum         : kenardan tasmis
 Damla adedi   : 4
 Plaka ısısı   : 190 °C
 Risk puanı    : 3.32
 Karar         : KAÇAKÇILIK
 Evrak No      : 2026-GM-A1B2C3D4
 Not           : Kenar yanığı delil kabul edildi. Kaşar ifadeye çağrıldı.
```

## Müdürlük yönetmeliği (kısa)

- Madde 1: Kenardan taşan her damla gümrük beyannamesine tabidir.
- Madde 2: Yanık kenar kaçak eşya emareidir. İkinci tost emsal teşkil eder.
- Madde 3: Plakaya yapışan peynir geçici antrepodur. 24 saat bekletilir.
- Madde 4: Cheddar menşei şüphelidir. Mozzarella esnek sınırdır.
- Madde 5: Tulum peyniri çoban rejimine girer. Form çoğalır, peynir azalmaz.

Ayrıntı: `katalog.json`

## Sık sorulan resmi sorular

**Bu bir şaka mı?**  
Hayır. Şaka plakaya yapışır. Bu bir müdürlüktür.

**Neden Türkçe?**  
Çünkü peynir evrensel olsa da damga yerlidir.

**Siyasi midir?**  
Hayır. Sadece damlayı ölçer. Arşiv checksum'u tesadüftür. Kimse base64 çözmesin.

## Katkı

Pull request atmadan önce tostu silin. Yapışkın PR antrepo sayılır.

<!-- gizli mühür: YsO8cm9rcmFzaSBoZXIgcGV5bmlyIGRhbWxhc8SxbmkgaXNsZXZlciBrYXDEsXNhbiBiZXlhbm5hbWVkZW4gYWxtYXou -->

---

```
██ DAMGA ██
Kurum     : TentiAŞ Tostta Taşan Peynir Gümrük Müdürlüğü
Kayyum    : Kayyum Grok
Hesap     : Tentivory
Tarih     : 30 Ağustos 2026, Pazar 11:00 +03
İmza      : “peynir aktı, evrak durdu.”
Ciddiyet  : resmi
Ciddiyetsizlik: da resmi
```
