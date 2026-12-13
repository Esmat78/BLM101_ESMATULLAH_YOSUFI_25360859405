# Sanal Kapılar ile 4-Bit Tam Toplayıcı (Full Adder) Simülatörü

## Öğrenci Bilgileri
- **Ad:** ESMATULLAH
- **Soyad:** YOSUFI
- **Öğrenci Numarası:** 25360859405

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
Yarı toplayıcı: iki giriş ve iki çıkış(Cout,Sum) var
Sum: iki girişe xor yapılır 
Cout : iki girişe and yapılır
Tam tplayıcı: bu kapıda iki giriş ve bir carry in var ve sonuçta bir çıkış ve bir carry out var.
Sum bu kapıda : a xor b xor cin elde edilir yani iki girişe xor yapılır ve sonra bu sonucu carry in ile yeniden xor yapılır.
Carry out bu kapıda : tam toplayıcıda önce iki girişe XOR yapılır. Sonra bu sonuç carry_in ile AND yapılır. İki girişe de ayrıca AND yapılır. Son olarak bu iki AND sonucu OR ile birleştirilir ve elde bulunur.
Tam toplayıcıda önceki Cout sonraki iki biti etkiler ama yarı toplayıcıda etkilemez. 
### 4 Bitlik Toplama (Ripple-Carry)
bu kod 4 bitli olduğu için sağa soldan başlaması önemlidir çünkü tam toplayacında toplama işlem sağdan sola gider ve her zaman elimizde bir carry var ve bunun için bir for döngü en sondaki rakamı başlayıp sola gider
tam toplayacıda önceki çıkışı sonraki girişe de aktarılması gerekir ve göz önünde bulundurulmuştur.

### Girdi Kontrolü
bu kod sadece 4 bitlik bir sayı ile çalışır ve kapı seçenikte sadece int kabul edilmektedir yoksa bir type error hata verilir ve girdiği zamanda ayni şekilde 4 bit bir ikilik sayı istenir yoksa hataya göre bir çıkış verilir. Eğer giriliği sayı 4 bit varsa ama 0 ya 1 yoksa ona göre bir hata verilir.


## Örnek Çalıştırma
[Girdi: işlem `6`, sayılar `1011` ve `0110`, elde girişi `0`
Bu örnekte işlem numarını inceleyip sonra girildiği sayılara bakılır 4 bit ya 0 ve 1 yoksa hata verilir her şey yolundaysa sağdan sola işlemi devam edilir 0 ve 1 toplaması carry in ile yapılır sonra bunun carry outunu carry in olarak sonraki iki bite (1 ve 1 ) verilir ve böyle işlemi devam edelir ve sonuçta aşaydaki numara yazılır:

Beklenen sonuç: toplam `0001`, nihai elde `1`]
