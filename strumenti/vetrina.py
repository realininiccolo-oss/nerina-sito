"""Le cinque pagine nuove di nerina.eu (chat VETRINA, 25/12/2026; D-VT).

I file consegnati stanno in sorgenti/vetrina/ così come sono arrivati (con .txt in fondo, perché il sito pubblica anche
sorgenti/ e quelle copie non devono sembrare pagine). Qui si cambiano solo:
- gli indirizzi: da relativi a relativi alla radice (/per-te/, /immagini/…);
- il <head>: la favicon e, sulla casa, le due lingue;
- le frasi di CORREZIONI, dove la pagina diceva una cosa diversa da informativa o termini (vince il testo legale).
costruisci.py le scrive; controlla.py (controlli 23-27) le ricontrolla.
"""
import pathlib
import re
import sys

RADICE = pathlib.Path(__file__).resolve().parent.parent
SORGENTI = RADICE / "sorgenti" / "vetrina"

# nome del file consegnato -> indirizzo
INDIRIZZI = {"casa": "/", "per-te": "/per-te/", "mestieri": "/mestieri/", "associazioni": "/associazioni/",
             "sicurezza": "/sicurezza/"}
FILE = {nome: url.lstrip("/") + "index.html" for nome, url in INDIRIZZI.items()}

# (pagina, testo consegnato, testo corretto). Ogni testo consegnato deve esserci una volta sola.
CORREZIONI = [
    # Informativa, «Dati obbligatori e facoltativi» e «La foto profilo»: nome e foto servono per avere l'account.
    ("sicurezza",
     "<p>No. Si parte dal nome utente. Nome e foto li mostri a chi vuoi tu, quando vuoi tu.</p>",
     "<p>A noi sì: per l’account servono il nome vero, un documento e una foto del viso. Agli altri no: si parte dal "
     "nome utente. Nome e foto li mostri a chi vuoi tu, quando vuoi tu.</p>"),
    # Informativa, «Rivela dati» e «Chi vede i tuoi dati»: nome, cognome ed età si mostrano a una persona per volta;
    # foto e argomenti hanno cinque livelli. La tabella di quattro colonne è l'aspetto nuovo.
    ("sicurezza",
     "</fieldset></div></div><figure",
     "</fieldset></div><p class=\"stato\"><strong>Oggi nell’app:</strong> nome, cognome ed età li mostri a una persona "
     "per volta; per la foto e gli argomenti scegli fra cinque livelli. <strong class=\"arrivo\">In arrivo:</strong> "
     "questa tabella.</p></div><figure"),
    # Informativa, «Proposte, incontri, eventi e Wind»: chi vede che partecipi, di partenza nessuno.
    ("associazioni",
     "<li>Chi è nuovo lo sapete prima, così lo accogliete</li>",
     "<li>Chi è nuovo, se vuole, ve lo dice prima, così lo accogliete</li>"),
]

# (pagina, frase della pagina, pagina legale, frase della pagina legale): devono esserci tutte e due. Se un testo legale
# cambia, il controllo 25 si ferma e la pagina va riletta.
FRASI_LEGALI = [
    ("sicurezza", "24 ore Al più, il testo di ciò che dici al passero", "informativa",
     "Testo delle conversazioni con il passero messaggi della chat breve al più 24 ore"),
    ("sicurezza", "49 giorni Le foglie", "informativa", "Abbinamenti e foglie 49 giorni"),
    ("sicurezza", "12 mesi Le note che il passero tiene", "informativa", "Note di memoria del passero 12 mesi"),
    ("sicurezza", "Subito Quando elimini l'account dall'app, cancelliamo i tuoi dati", "elimina-account",
     "cancelliamo i tuoi dati e distruggiamo la chiave che li cifra. Dopo non si può tornare indietro. "
     "Non è una sospensione. Dall'app: subito."),
    ("sicurezza", "Poche cose restano per un tempo limitato, senza il tuo nome", "elimina-account",
     "Resta poco, senza il tuo nome, e solo per il tempo scritto qui."),
    ("sicurezza", "Un documento, dai 16 anni", "termini", "Età: devi avere almeno 16 anni."),
    ("sicurezza", "La connessione e la chat finiscono, e vale per tutti i nomi utente di quella persona", "termini",
     "Il blocco vale per tutti gli username di quella persona; la connessione e la chat finiscono."),
    ("sicurezza", "La segnalazione la legge una persona", "termini", "la esamina una persona, non un programma"),
    ("sicurezza", "per l'account servono il nome vero, un documento e una foto del viso", "informativa",
     "Per avere l'account servono email (con il codice di conferma), password, nome, cognome, data di nascita, la "
     "verifica con Didit, almeno un username e la foto profilo"),
    ("sicurezza", "nome, cognome ed età li mostri a una persona per volta", "informativa",
     "Ciò che mostri lo vede solo quella persona, in quella foglia o connessione"),
    ("sicurezza", "scegli fra cinque livelli", "informativa", "Ogni dato del profilo ha uno di 5 livelli."),
    ("sicurezza", "Durante la prova niente, e non si può comprare niente", "aziende",
     "Nel pilota Nerina è gratuita e non si può comprare niente."),
    ("per-te", "chi ha più di 20 anni non può mandarti un invito", "termini",
     "chi ha più di 20 anni non può raggiungerti con un invito"),
    ("per-te", "Nerina non prende soldi", "termini", "non gestisce denaro"),
    ("per-te", "Chi ci va, solo se ha scelto di dirlo", "informativa", "chi vede che partecipi (di partenza nessuno)"),
    ("casa", "Né i tuoi, né elenchi di contatti", "aziende", "Non vendiamo dati delle persone, né elenchi di contatti."),
    ("casa", "E non li usiamo per addestrare modelli", "termini",
     "non li vendiamo e non li usiamo per addestrare modelli di intelligenza artificiale"),
    ("associazioni", "controlla che l'impresa esista e che chi la iscrive la rappresenti", "informativa",
     "verifichiamo con Didit che l'impresa esista e che tu la rappresenti"),
    ("associazioni", "Chi è nuovo, se vuole, ve lo dice prima", "informativa",
     "chi vede che partecipi (di partenza nessuno)"),
]

ICONA = '<link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32">\n'
LINGUE = ('<link rel="alternate" hreflang="it" href="https://nerina.eu/">\n'
          '<link rel="alternate" hreflang="en" href="https://nerina.eu/en/">\n'
          '<link rel="alternate" hreflang="x-default" href="https://nerina.eu/">\n')


def originale(nome):
    return (SORGENTI / f"{nome}.txt").read_text(encoding="utf-8")


def pagina(nome):
    t = originale(f"{nome}.html")
    for dove, prima, dopo in CORREZIONI:
        if dove == nome:
            if t.count(prima) != 1:
                sys.exit(f"sorgenti/vetrina/{nome}.html.txt: «{prima[:50]}…» trovato {t.count(prima)} volte, atteso 1")
            t = t.replace(prima, dopo)
    for altra, url in INDIRIZZI.items():
        t = re.sub(rf'href="{altra}\.html(#[^"]*)?"', lambda m: f'href="{url}{m.group(1) or ""}"', t)
    t = re.sub(r'(src|srcset|data-viva|href)="(immagini/|caratteri/|sito-nuovo\.)', r'\1="/\2', t)
    foglio = '<link rel="stylesheet" href="/sito-nuovo.css">\n'
    if t.count(foglio) != 1:
        sys.exit(f"sorgenti/vetrina/{nome}.html.txt: il foglio di stile non è dove ci si aspetta")
    return t.replace(foglio, (LINGUE if nome == "casa" else "") + ICONA + foglio)


def js():
    t = originale("sito-nuovo.js")
    if t.count("'immagini/") != 3:
        sys.exit(f"sito-nuovo.js: {t.count(chr(39) + 'immagini/')} percorsi, attesi 3")
    return t.replace("'immagini/", "'/immagini/")


def file():
    """{percorso nel sito: testo} di tutto ciò che questo modulo scrive."""
    r = {FILE[nome]: pagina(nome) for nome in INDIRIZZI}
    r["sito-nuovo.js"] = js()
    r["sito-nuovo.css"] = originale("sito-nuovo.css")
    return r


def scrivi():
    for percorso, testo in file().items():
        f = RADICE / percorso
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(testo, encoding="utf-8", newline="\n")
        print("scritta", percorso)
