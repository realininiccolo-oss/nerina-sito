"""Gettoni del tema Recanati (chiaro e scuro), gli unici colori del sito (identità v1, D-IO del 4/12).

Valori di note-code\\identita-v1: accesso\\kit.md §1 (Recanati chiaro) e allegato-identita-v1.md §1 (Recanati scuro).
Nessun altro colore: le miscele sono color-mix(in oklab, …) di questi, in stile.css. controlla.py li confronta con il
kit (controllo 20) e misura i contrasti (controllo 6).
"""

RECANATI = {
    "chiaro": dict(carta="#f8f1e6", carta_alta="#fffaf2", inchiostro="#23170f", inchiostro_2="#5c4b40",
                   inchiostro_3="#6f5f53", salvia="#a4432a"),
    "scuro": dict(carta="#1a120d", carta_alta="#251a14", inchiostro="#f1e8de", inchiostro_2="#c2b3a6",
                  inchiostro_3="#a19385", salvia="#e48a68"),
}


def _blocco(valori):
    return "".join(f"--{k.replace('_', '-')}:{v};" for k, v in valori.items())


def variabili_css():
    """Le variabili CSS: chiaro in :root, scuro secondo prefers-color-scheme, di nuovo chiaro per la stampa."""
    return (f":root{{color-scheme:light dark;{_blocco(RECANATI['chiaro'])}}}\n"
            f"@media (prefers-color-scheme: dark){{:root{{{_blocco(RECANATI['scuro'])}}}}}\n"
            f"@media print{{:root{{color-scheme:light;{_blocco(RECANATI['chiaro'])}}}}}\n")
