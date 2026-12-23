# Türkiye bankacılık sektörü analizi

BDDK ve TCMB'nin herkese açık verisiyle Türk bankacılık sektörüne bakıyorum. Merak ettiğim şeyler basit: krediler gerçekten büyüyor mu, yoksa büyüme enflasyondan mı ibaret? Geri ödenmeyen krediler nerede birikiyor? Kamu, özel ve yabancı bankalar bu tabloda nerede duruyor?

Proje yapım aşamasında. Plan ve sorular aşağıda, sonuçlar ilerledikçe eklenecek.

## Neden bu proje

BDDK her ay sektörün kredi, mevduat ve oran tablolarını yayımlıyor. Ama sitesi aynı anda tek bir ayı gösteriyor, birden çok ay seçemiyorsunuz. 2012'den bugüne bir eğilim görmek için 160'tan fazla tabloyu tek tek indirmek gerekiyor. Bu projede o veriyi script'lerle çekip tek bir veritabanında topluyorum, soruları da SQL ile cevaplıyorum.

## Cevaplamaya çalıştığım sorular

1. Krediler enflasyondan hızlı mı büyüyor? (TÜFE ile reel büyüme)
2. Takipteki krediler hangi kredi türünde artıyor?
3. Takipteki kredi oranı ne zaman yükselmeye başladı?
4. Kamu, özel, yabancı ve katılım bankaları birbirinden nasıl ayrışıyor?
5. Kartla harcama hangi sektörlerde reel olarak artıyor?

## İlk bakış: Eylül 2026

Henüz zaman serisi yok, ama tek bir ayın tablosu bile ilginç bir şey gösteriyor. Sektör genelinde takipteki alacakların toplam nakdi kredilere oranı %3,05. Kredi türlerine bölünce tablo değişiyor:

| Kredi türü | Takipteki oranı (yaklaşık) |
| --- | --- |
| Konut | %0,2 |
| Taşıt | %1,3 |
| İhtiyaç | %6,3-6,7 |
| Bireysel kredi kartı | %5,3-5,6 |
| Ticari taksitli | %3,8-4,0 |

Sorun bireysel tarafta toplanıyor: ihtiyaç kredisi ve kredi kartında oran sektör ortalamasının neredeyse iki katı. Konut kredisinde ise sıfıra yakın, insanlar evlerini riske atmamak için o taksiti önce ödüyor olabilir.

Aralık vermemin sebebi oranın iki şekilde hesaplanabilmesi: takipteki / kredi ya da takipteki / (kredi + takipteki). BDDK'nın %3,05'i hangi tanımla hesapladığını netleştirince tek rakama indireceğim.

Kaynak: BDDK Aylık Bülten, Tüketici Kredileri ve Rasyolar tabloları, Eylül 2026.

## Veri kaynakları

- **BDDK Aylık Bülten:** krediler, tüketici kredileri, mevduat ve oranlar. 2002'den beri aylık, banka grubu bazında. Tek tek bankaların verisi yok.
- **TCMB EVDS:** TÜFE, politika faizi, USD/TL ve haftalık kartlı harcamalar.

Veri dosyaları repoda yok. Script'ler veriyi indirip `data/` klasörüne yazıyor, bu klasör `.gitignore`'da.

## Yöntem

1. Python script'leri BDDK ve EVDS verisini çekip temizliyor.
2. Veri PostgreSQL'de bir star schema'ya yükleniyor: tarih, banka grubu, kalem ve para birimi boyutları, ortada bir değerler tablosu.
3. Analizler SQL ile yapılıyor. Büyüme için LAG, eğilimler için hareketli ortalama, sıralamalar için window function'lar.
4. Sonraki aşamada bir Power BI panosu ve makro senaryolara göre basit bir takipteki kredi stres testi eklenecek.
## Veritabanı şeması

```mermaid
erDiagram
    tarih ||--o{ kredi : ""
    banka_grubu ||--o{ kredi : ""
    kalem ||--o{ kredi : ""
    para_birimi ||--o{ kredi : ""
    vade ||--o{ kredi : ""
    tarih ||--o{ rasyo : ""
    banka_grubu ||--o{ rasyo : ""
    kalem ||--o{ rasyo : ""

    kredi {
        date tarih
        int grup_kod
        int kalem_id
        text pb_kod
        text vade_kod
        numeric deger
    }
    rasyo {
        date tarih
        int grup_kod
        int kalem_id
        numeric deger
    }
```

`kredi` tutarları (milyon TL), `rasyo` BDDK'nın hazır oranlarını tutuyor. Diğer tablolar boyut tabloları.

## Klasör yapısı

```
data/      indirilen veri (git'e girmiyor)
scripts/   veri çekme ve yükleme
sql/       şema ve analiz sorguları
```

## Durum
- [x] Repo ve proje yapısı
- [x] BDDK veri çekme
- [x] EVDS veri çekme
- [x] PostgreSQL şeması
- [ ] Veriyi PostgreSQL'e yükleme
- [ ] SQL analizleri
- [ ] Power BI panosu

## İletişim

Helin Okmen, [LinkedIn](https://www.linkedin.com/in/helin-ökmen-705877225/)
