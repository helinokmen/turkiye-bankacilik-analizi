import truststore
truststore.inject_into_ssl()

import os
from datetime import date
import pybrsa

TABLOLAR = { 3: "krediler", 4: "tuketici_kredileri", 15: "rasyolar" }
GRUPLAR = { 10001: "sektor", 10005: "yerli_ozel", 10006: "kamu", 10007: "yabanci", 10003: "katilim" }

BASLANGIC_YIL = 2012
KLASOR = "data/raw"

def son_ay():
    bugun = date.today()
    yil = bugun.year
    ay = bugun.month - 2

    if ay <= 0:
        ay = ay + 12
        yil = yil - 1

    return yil, ay

bitis_yil, bitis_ay = son_ay()
os.makedirs( KLASOR, exist_ok = True )

for tablo_no, tablo_adi in TABLOLAR.items():
    for grup_kod, grup_adi in GRUPLAR.items():
        dosya = os.path.join( KLASOR, f"{tablo_adi}_{grup_adi}.csv" )

        if os.path.exists( dosya ):
            print( f"Zaten var, atlandı: {dosya}" )
            continue

        df = pybrsa.fetch_bddk(
            start_year = BASLANGIC_YIL, start_month = 1,
            end_year = bitis_yil, end_month = bitis_ay,
            table_no = tablo_no, grup_kod = grup_kod
        )

        hatalar = df.attrs.get( "fetch_info", {} ).get( "errors", [] )
        if hatalar:
            print( f"UYARI: {len( hatalar )} ay inmedi: {hatalar}" )

        df.to_csv( dosya, index = False )
        print( f"Kaydedildi: {dosya} ( {len( df )} satır )" )