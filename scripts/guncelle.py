# Refreshes all raw data in one command: BDDK first, then EVDS.
# Run from the project root: python3 scripts/guncelle.py

import subprocess
import sys
from datetime import datetime

# Scripts to run, in order. Paths are relative to the project root.
SCRIPTS = [ "scripts/fetch_bddk.py", "scripts/fetch_evds.py" ]


def run_script( path ):
    start = datetime.now()
    print( f">> {path} started ({start.strftime( '%H:%M:%S' )})" )

    subprocess.run([sys.executable,path], check = True)

    end = datetime.now()
    print( f"<< {path} finished in {end - start}" )

def main():
    for path in SCRIPTS:
        try:
            run_script(path)
        except subprocess.CalledProcessError:
            print( f"!! {path} failed, stopping." )
            sys.exit( 1 )

    print("All data updated")



if __name__ == "__main__":
    main()
