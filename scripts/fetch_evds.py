import os
from datetime import date
from dotenv import load_dotenv
from evds import evdsAPI

# 1. Ayarlar
SERILER = {
    "tufe": "TP.TUKFIY2025.GENEL",
    "politika_faizi": "TP.BISPOLFAIZ.TUR",
    "usd_try": "TP.DK.USD.A.YTL"
}
BASLANGIC = "01-01-2012"
KLASOR = "data/raw/evds"
KART_GRUBU = "bie_kkhartut"

# 2. Bağlantı
load_dotenv()
evds = evdsAPI( os.getenv( "EVDS_API_KEY" ) )

bitis = date.today().strftime( "%d-%m-%Y" )
os.makedirs( KLASOR, exist_ok = True )

# 3. Döngü
for ad, kod in SERILER.items():
    df = evds.get_data( [ kod ], startdate = BASLANGIC, enddate = bitis, frequency = 5, aggregation_types = "avg" )
    dosya = os.path.join( KLASOR, f"{ad}.csv" )
    df.to_csv( dosya, index = False )

    print( f"Kaydedildi: {dosya} ( {len( df )} satır, {df[ 'Tarih' ].iloc[ 0 ]} → {df[ 'Tarih' ].iloc[ -1 ]} )" )

# 4. Kartlı harcama: grubun tüm sektörleri
kart_seriler = evds.get_series( KART_GRUBU )
kodlar = kart_seriler[ "SERIE_CODE" ].tolist()
print( f"Kart grubunda {len( kodlar )} seri bulundu" )

df = evds.get_data( kodlar, startdate = BASLANGIC, enddate = bitis )

dosya = os.path.join( KLASOR, "kart_harcama.csv" )
df.to_csv( dosya, index = False )
print( f"Kaydedildi: {dosya} ( {len( df )} satır, {df[ 'Tarih' ].iloc[ 0 ]} → {df[ 'Tarih' ].iloc[ -1 ]} )" )

kart_seriler.to_csv( os.path.join( KLASOR, "kart_sektor_adlari.csv" ), index = False )
print( "Kaydedildi: kart_sektor_adlari.csv" )