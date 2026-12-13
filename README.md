# Sanal Kapılar ile 4-Bit Tam Toplayıcı (Full Adder) Simülatörü

## Öğrenci Bilgileri
- **Ad:** [ESMATULLAH]
- **Soyad:** [YOSUFI]
- **Öğrenci Numarası:** [25360859405]

## Proje Konusu
1. Proje: Sayısal Mantık ve Aritmetik Devreler (Full Adder Simülatörü)

## Kurulum ve Çalıştırma
- Gereken sürüm: Python 3.6 veya üzeri
- Ek kütüphane gerekmez.

```bash
python src/LogicGatesKodları.py
```

Program önce işlem numarasını, ardından 4 bitlik ikilik sayıları ister. Tam toplayıcı (6) seçilirse başlangıç elde değeri (0 veya 1) de sorulur.

## Fonksiyonlar

| Fonksiyon | Girdi | Çıktı |
|---|---|---|
| `AND_Gate` | 2 bit | AND sonucu |
| `Or_Gate` | 2 bit | OR sonucu |
| `NOT_Gate` | 1 bit | Bitin tersi |
| `XOR_Gate` | 2 bit | XOR sonucu |
| `Half_Adder_Gate` | 2 bit | (elde, toplam) |
| `Full_Adder_Gate` | 2 bit + elde girişi | (elde, toplam) |

## Algoritma Açıklaması

### Yarı ve Tam Toplayıcı
[Yarı toplayacıda iki giriş(iki tek bilik) var ama tam toplayacıda bu iki girişe rağmen bir önceki basamaktan taşınan elde bitine hesaba aktırır ve çekiş yarı toplayacında bir önceki carry(bu iki bitin toplamasından elde edelir) sonraki bitini etkelemez ama top toplayacı olarak önceki carry basamak sonraki iki girişi etkeler]

### 4 Bitlik Toplama (Ripple-Carry)
[bu kod 4 bitli olduğu için sağ ya soldan başlaması önemlidir çünkü tam toplayacında toplama işlem sağdan sola gider ve her zaman elimizde bir carry var ve bunun için bir for döngü en sondaki rakamı başlayıp sola gider
tam toplayacıda önceki çekişi sonraki girişe de aktarılması gerekir ve göz önünde bulundurulmuştur.]

### Girdi Kontrolü
[bu kod sadece 4 bitlik bir sayı ile çalışır ve gate seçenikte sadece int kabul edelmektedir yoksa bir type error hata verir ve girdiği zamanda ayni şekilde 4 bit bir ikilik sayı istenir yoksa hataya göre bir çekiş verilir.]

## Örnek Çalıştırma
[Girdi: işlem `6`, sayılar `1011` ve `0110`, elde girişi `0`
Bu örnekte işlem numarını inceleyip sonra girildiği sayılara bakalır 4 bit ya 0 ve 1 yoksa hata verilir her şey yolundaysa sağdan sola işlemi devam edelir 0 ve 1 toplaması carry in ile yapılır sonra bunun carry outunu carry in olarak sonraki iki bite (1 ve 1 ) verilir ve böyle işlemi edelir ve sonuçta aşaydaki numara yazılır:

Beklenen sonuç: toplam `0001`, nihai elde `1`]
