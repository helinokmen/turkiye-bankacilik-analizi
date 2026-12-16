import os
from dotenv import load_dotenv
from evds import evdsAPI

load_dotenv()
evds = evdsAPI( os.getenv( "EVDS_API_KEY" ) )

SERILER = {
    "tufe": "TP.TUKFIY2025.GENEL",
    "politika_faizi": "TP.BISPOLFAIZ.TUR",
    "usd_try": "TP.DK.USD.A.YTL",
    "kart_toplam": "TP.KKHARTUT.KT1"
}

for ad, kod in SERILER.items():
    df = evds.get_data( [ kod ], startdate = "01-01-2024", enddate = "31-03-2024" )
    print( f"\n=== {ad} ( {kod} ) ===  {len( df )} satır" )
    print( df.head( 3 ).to_string() )