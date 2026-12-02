"""Gettoni del tema Recanati (chiaro e scuro), gli unici del sito semplice (spec §8.1).

[I] `gettoni.json` di «Nerina Sistema» non c'è in note-code\\identita-v1: si usano i gettoni Recanati che stavano in
temi.css (valori di token-v12.css dell'app, Recanati v3). Il lavoro che scrive sito.css li mette come variabili CSS;
controlla.py (controllo 6) misura i contrasti da qui.
"""

RECANATI = {
    "chiaro": dict(carta="#f8f1e6", carta_alta="#fffaf2", carta_bassa="#efe5d6", inchiostro="#23170f",
                   inchiostro_2="#5c4b40", inchiostro_3="#6f5f53", bordo="#e2d5c4", bordo_forte="#8e7d6e",
                   primario="#a4432a", primario_forte="#86331e", primario_tenue="#f7ddd0", primario_testo="#92391f",
                   ambra="#d99a1e", ambra_testo="#8a5a00", ambra_tenue="#f9eac8", su_primario="#fffaf2"),
    "scuro": dict(carta="#1a120d", carta_alta="#251a14", carta_bassa="#120c08", inchiostro="#f1e8de",
                  inchiostro_2="#c2b3a6", inchiostro_3="#a19385", bordo="#3b2c23", bordo_forte="#75655a",
                  primario="#e48a68", primario_forte="#f0a383", primario_tenue="#43221a", primario_testo="#eb9877",
                  ambra="#e8b54a", ambra_testo="#efc568", ambra_tenue="#3e2c0c", su_primario="#120c08"),
}


def _blocco(valori):
    return "".join(f"--{k.replace('_', '-')}:{v};" for k, v in valori.items())


def variabili_css():
    """Le variabili CSS dei due modi: chiaro in :root, scuro secondo prefers-color-scheme."""
    return (f":root{{color-scheme:light dark;{_blocco(RECANATI['chiaro'])}}}\n"
            f"@media (prefers-color-scheme: dark){{:root{{{_blocco(RECANATI['scuro'])}}}}}\n")
