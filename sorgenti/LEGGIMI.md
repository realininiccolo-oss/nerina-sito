# Sorgenti delle pagine

## legali/

Le 10 pagine legali di nerina.eu (italiano e inglese), esportate dal prototipo di Nerina.

- Commit del prototipo: `a9ee173210270d79f290d307615b9bdd41851cd4` (ramo pagine-per-google, non ancora su main); termini da `928d6187`
- `elimina-account` (it, en) rifatta il 24/12/2026 da `d3698bae` (ramo pagine-due-righe, non ancora su main), testi di @legale Q1 parte 1
- `informativa` (it, en) rifatta il 24/12/2026 da `01383a749` (ramo informativa-331, non ancora su main): versione 3.3.1
- Data dell'esportazione: 23/12/2026 (sicurezza-minori, elimina-account, contatti, it e en); informativa e termini 18/12/2026
- Testi: `docs/legale/informativa-bozza.md` e `termini-uso-bozza.md` (informativa versione 3.3.1 del 24/12/2026, termini versione 2 del 24/11/2026);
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

## vetrina/

Le cinque pagine nuove, lo stile e lo script della chat VETRINA (25/12/2026, D-VT), come sono arrivati, con `.txt` in
fondo al nome: anche questa cartella finisce online e le copie non devono sembrare pagine. `strumenti/vetrina.py` ne fa
`/`, `/per-te/`, `/mestieri/`, `/associazioni/`, `/sicurezza/`, `sito-nuovo.css` e `sito-nuovo.js`: cambia solo gli
indirizzi, il `<head>` e le frasi dell'elenco `CORREZIONI`, dove vinceva il testo legale. Immagini in `immagini/`,
carattere in `caratteri/`.

Per aggiornarle: si sostituisce il file qui, poi `costruisci.py` e `controlla.py`. Se cambiano informativa o termini, il
controllo 25 dice quali frasi delle pagine nuove rileggere.
