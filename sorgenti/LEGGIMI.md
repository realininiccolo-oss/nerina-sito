# Sorgenti delle pagine

## legali/

Le 10 pagine legali di nerina.eu (italiano e inglese), esportate dal prototipo di Nerina.

- Commit del prototipo: `7c352a26f3c0bf847a9308f53d21c2f1414769ec` (ramo informativa-31, non ancora unito su main)
- Data dell'esportazione: 08/12/2026
- Testi: `docs/legale/informativa-bozza.md` e `termini-uso-bozza.md` (informativa versione 3.1 del 7/12/2026, termini versione 2 del 24/11/2026);
  `src/prototipo/passero/web/pagine/` per le altre pagine e per l'inglese; dati da `config/gestore.yaml`

`strumenti/costruisci.py` tiene di ogni pagina `<head>` e `<main>`; testata e piè di pagina li rifà (le voci del piè e
il link all'altra lingua li legge da qui). I testi di `<main>` sono di @legale: qui non si scrivono e non si correggono.

## Rifare l'esportazione

Il comando è quello di `scripts/esporta_sito.py --solo-pagine`, con `pagine.SITO_FERMO` svuotato **solo in memoria**.
Senza, informativa e termini escono dalle copie ferme del 30/10/2026 (`docs/legale/sito-pubblicato/`) e non dai testi
di oggi. Dalla radice del prototipo, con il suo ambiente Python (la cartella di uscita viene cancellata e rifatta:
sceglierne una nuova, fuori dai due repository):

    python -B -X utf8 -c "from prototipo.passero.web import pagine, sito_statico; pagine.SITO_FERMO.clear(); sito_statico.esporta('<uscita>')"

Poi si copiano in `legali/`, con lo stesso albero, i 10 `index.html` di: `informativa`, `en/informativa`, `termini`,
`en/terms`, `sicurezza-minori`, `en/child-safety`, `elimina-account`, `en/delete-account`, `contatti`, `en/contact`.
Le due pagine iniziali esportate non servono: il sito le genera da sé.

Dopo: `python3 strumenti/costruisci.py` e `python3 strumenti/controlla.py`.
