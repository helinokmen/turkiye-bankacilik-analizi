import os
import pandas as pd

KLASOR = "data/raw"

for dosya in sorted( os.listdir( KLASOR ) ):
    if not dosya.endswith( ".csv" ):
        continue

    df = pd.read_csv( os.path.join( KLASOR, dosya ) )
    ay_sayisi = df[ "period" ].nunique()
    print( f"{dosya:35} {len( df ):6} satır  {ay_sayisi:4} ay  {df[ 'period' ].min()} → {df[ 'period' ].max()}" )