import json
import sys 
from pathlib import Path
from datetime import date

TOTALE = 587
FILE = Path("progresso.json")
LUNGHEZZA_BARRA = 30 
DATA_FINE = date(2027, 1, 1)

def carica(): 
    if FILE.exists():
        return json.loads(FILE.read_text())["fatte"]
        return 62

def salva(fatte):
     FILE.write_text(json.dumps({"fatte": fatte}))

def mostra(fatte):
    percentuale = fatte/TOTALE
    piene = int(LUNGHEZZA_BARRA * percentuale)
    barra = "█" * piene + "░" * (LUNGHEZZA_BARRA - piene)
    mancanti = TOTALI - fatte

print(f'[{barra]} {percentuale:.1%}')
print(f'Fatte: {fatte}/{TOTALE} | Mancanti: {mancanti}')
giorni_rimasti = (DATA_FINE - date.today()).days
    if giorni_rimasti > 0 and mancanti > 0:
        al_giorno = mancanti / giorni_rimasti
        print(f"Per finire entro il {DATA_FINE}: {al_giorno:.1f} lezioni al giorno")
    elif mancanti == 0:
        print("Hai finito il corso!")
    else:
        print("La data di fine è già passata.")

fatte = carica()
if len(sys.argv) > 1 and sys.argv[1] == '+':
    quante = int(sys.argv[2]) if len (sys.argv) > 2 else 1 
    fatte = min(fatte + quante, TOTALE)
    salva(fatte)

mostra(fatte)
