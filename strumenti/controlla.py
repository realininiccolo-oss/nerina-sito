"""Controlli prima della pubblicazione di nerina.eu («sito semplice», spec §10, 1/12/2026).

Uso: uv run --no-project python -X utf8 strumenti/controlla.py   (dalla radice del repository). Esce con 1 se un
controllo fallisce. Ogni errore è scritto con il numero del controllo fra parentesi quadre.
1. Il nome del titolare compare solo in informativa e termini (it, en).
2. Nessuna risorsa fuori da nerina.eu: zero <style>, zero style= in linea, nessun @import o url() esterno nel CSS,
   nessun sito.js. <script>: solo <script src="/passero.js" defer> nelle due home (lavoro 01 del 5/12: il passero si
   muove), senza testo dentro; passero.js senza indirizzi, richieste di rete, cookie o memoria del browser.
3. Ogni collegamento interno, ogni immagine (src, srcset) e ogni ancora porta a qualcosa che esiste.
4. noindex = quello di sorgenti/legali/ + 404.html + «Per le aziende» (se config.AZIENDE_NOINDEX); la home no.
   Un segnaposto «[?]» o «[da completare]» in una pagina vuole il noindex.
5. Testo visibile di <main> delle 10 pagine legali uguale a sorgenti/legali/ (salvo le frasi col nome). [test cambiato,
   lavoro 01 del 5/12] Home e «Iscriviti» hanno il piè di pagina corto (Informativa · Termini · Elimina l'account) e
   nient'altro nel piè: la riga di Nerina Devs resta nel piè delle altre pagine (controllo 19).
6. Contrasto ≥ 4,5:1 per testo, link e pulsanti pieni, chiaro e scuro (gettoni Recanati di strumenti/gettoni.py).
7. Lingua e hreflang: <html lang>, hreflang it/en/x-default. [test cambiato, lavoro 01 del 5/12] Il selettore è una
   bandiera sola, senza sigle: un collegamento alla pagina sorella nell'altra lingua, con hreflang e l'etichetta
   «English» o «Italiano».
8. Parità it/en di home, «Iscriviti» e «Per le aziende»: stessi blocchi, stesso ordine.
9. Parole vietate del §5 nelle pagine nuove (home, «Iscriviti», «Per le aziende»), it ed en.
10. Ogni frase con sigla presente nelle pagine è `vera` in strumenti/affermazioni.json (frasi in strumenti/testi.py).
11. §A.4: «Per le aziende» senza tabella né importi, con l'avviso B9, la frase del prezzo e l'etichetta Bozza/Draft.
12. Con config.APP_WEB vuoto nessun href verso /accedi o /registrati. [test cambiato, lavoro 01 del 5/12: «Accedi» porta
    a Google Play e «Iscriviti» alla lista d'attesa] L'unico href a Google Play è il pulsante «Accedi» delle due home,
    con l'indirizzo esatto di config.PLAY_ID; «Iscriviti» porta a /lista-attesa/ (/en/waiting-list/); con
    PLAY_PUBBLICA False nessun badge di Google Play.
13. Struttura accessibile: un <h1>, titoli senza salti, «Vai al contenuto», <main id="contenuto">, alt, width e height
    sulle immagini, collegamenti sottolineati, :focus-visible.
14. [test cambiato, lavoro 01 del 5/12] Peso della home al primo caricamento ≤ 1 MB trasferito (HTML, CSS, JS e SVG
    compressi con gzip come li manda GitHub Pages; caratteri latini, favicon, carta o lavagna; il modo più pesante).
    Stampa anche il peso senza compressione.
15. Collegamenti esterni solo mailto:, https://www.garanteprivacy.it e quelli già nei testi di @legale.
16. Immagini e caratteri: [test cambiato, lavoro 01 del 5/12] le due scene SVG (recanati-chiaro e -scuro, senza
    metadati, senza var(), senza riferimenti esterni né script) e la carta (carta-sfondo.webp, lavagna-sfondo.webp,
    645 × 1398); Piazzolla 400 e 600 (latin e latin-ext, woff2) con licenza OFL e fonti-v13.css locale con
    font-display: swap.
17. [test cambiato, lavoro 01 del 5/12] Home: titolo, h1 «Nerina» (la scritta), descrizione fatta solo delle sue frasi
    vere; in <main> solo, nell'ordine, la scena (role=img con il testo alternativo) col passero, la scritta, la riga A1
    (se `vera`), «Accedi» e «Iscriviti»; nessun'altra frase della home di prima; nessun modulo, nessun marchio; la
    scena è lo sfondo CSS immagini/scena/recanati-{chiaro,scuro}.svg e il passero ha lo stesso riquadro (passero.VISTA).
18. «Per le aziende» (lavoro 12, §4.3-4.4, §A.4): titolo, h1, descrizione fatta solo delle sue frasi vere; ordine
    apertura · elenchi · «Prezzi» con etichetta · B9 · frase del prezzo · «Scrivici» con il mailto; una voce non `vera`
    esce e, se di un elenco non resta niente, esce anche il suo titolo; nessun modulo, nessuna scena.
20. Identità v1 (D-IO, 4/12): i gettoni sono quelli di identita-v1 (kit.md; lo scuro dall'allegato §1) e in sito.css
    non c'è nessun altro colore; collegamenti in inchiostro sottolineati come il kit; niente corsivo; marchio nuovo
    (marchio-v1-*) e nessuna traccia del vecchio; favicon-32.png. [test cambiato, lavoro 02 del 5/12, D-JC] Home e
    «Iscriviti» senza il marchio col passero (0): hanno solo la scritta. Le altre pagine hanno il marchio piccolo (1);
    passero.css ha solo variabili --p-… (i colori del passero di Design).
21. «Iscriviti» (lavoro 01 del 5/12): titolo, h1 «Lista d'attesa», l'illustrazione, il testo, il pulsante mailto con
    l'oggetto già scritto, poi la nota sull'email identica a quella di prima (dove si raccolgono i dati); c'è solo se A8
    è `vera`; nessun modulo; piè di pagina corto. [test cambiato, lavoro 02 del 5/12, D-JC] Al posto del segnaposto
    l'illustrazione «lista-attesa» di Design (SVG locale 240 × 240, senza metadati, script o riferimenti esterni; alt
    di indice.txt in italiano; [test cambiato, lavoro 02 del 6/12] in inglese «A bench with a lit lantern», prima
    vuoto, D1 della regia); nella testata la scritta «nerina» della home (stesso file e stessa
    classe), che porta alla pagina iniziale.
22. Il passero (lavoro 01 del 5/12): nella home la posa ferma dello stato «attesa» è già scritta (senza JavaScript o con
    il movimento ridotto si vede quella); passero.js ascolta prefers-reduced-motion e ha i dati di
    strumenti/moto-attesa.json; tutti i gruppi che muove esistono.
[test cambiato, 26/12/2026, D-VT] La home italiana non è più quella del lavoro 01 del 5/12: è la «casa» di VETRINA. I
controlli 2, 5, 8, 9, 12, 14, 17, 20 e 22 sulla home valgono ora per la sola /en/, che resta com'era. Per le cinque
pagine nuove (strumenti/vetrina.py):
23. Le pagine, lo script e lo stile sono quelli che vetrina.py ricava da sorgenti/vetrina/; script solo /sito-nuovo.js
    (più l'elenco dei mestieri, che sono dati); ogni file nominato da pagine, script, stile ed elenco esiste; lo script
    non usa rete, cookie o memoria; le caselle e i pulsanti non mandano niente (nessun <form>); la bandiera porta a /en/.
24. Le cinque pagine legali in fondo a ogni pagina; «Anteprima» sotto ogni schermata; «Oggi nell'app» o «In arrivo»
    accanto a ogni caso, almeno a 16 px; la riga «Nerina è in prova» sulla casa e sui mestieri; niente store.
25. Le frasi su durate, età, verifica, prezzi e dati (vetrina.FRASI_LEGALI) ci sono, e c'è ancora la frase legale da cui
    vengono; nessuna promessa sulla pubblicità.
26. La casa pesa al più 1,5 MB al primo caricamento, passero animato compreso; le altre immagini si caricano quando
    servono; senza JavaScript e con meno movimento restano ferme.
27. Contrasto ≥ 4,5:1 delle coppie testo e fondo pieno di sito-nuovo.css; ≥ 3:1 per le cifre grandi e l'anello del fuoco.
"""
import gzip
import html.parser
import json
import pathlib
import re
import sys
from urllib.parse import urlparse

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import config  # noqa: E402
import gettoni  # noqa: E402
import passero  # noqa: E402
import testi  # noqa: E402
import vetrina  # noqa: E402

RADICE = pathlib.Path(__file__).resolve().parent.parent
SORGENTI = "sorgenti/legali/"
NOME = re.compile(r"Niccol|Realini")
PAGINE_LEGALI = [
    "contatti/index.html", "elimina-account/index.html", "sicurezza-minori/index.html",
    "informativa/index.html", "termini/index.html", "en/contact/index.html",
    "en/delete-account/index.html", "en/child-safety/index.html", "en/informativa/index.html", "en/terms/index.html",
]
HOME = ["en/index.html"]                       # la home di prima, ora solo in inglese
VETRINA = list(vetrina.FILE.values())
OSM = "https://www.openstreetmap.org/copyright"   # il credito che la licenza della mappa chiede
AZIENDE = ["aziende/index.html", "en/business/index.html"]
ATTESA = [u.lstrip("/") + "index.html" for u in testi.ATTESA["percorso"]]
NUOVE = HOME + ATTESA + AZIENDE
ILLUSTRAZIONE = "/immagini/illustrazioni/lista-attesa.svg"
# La pagina sorella di ogni pagina (it ↔ en).
SORELLA = {"index.html": "en/index.html", "aziende/index.html": "en/business/index.html", ATTESA[0]: ATTESA[1],
           "contatti/index.html": "en/contact/index.html", "elimina-account/index.html": "en/delete-account/index.html",
           "sicurezza-minori/index.html": "en/child-safety/index.html", "informativa/index.html": "en/informativa/index.html",
           "termini/index.html": "en/terms/index.html"}
SORELLA.update({v: k for k, v in list(SORELLA.items())})
CON_NOME = {s + p for p in ("informativa/index.html", "termini/index.html", "en/informativa/index.html",
                            "en/terms/index.html") for s in ("", SORGENTI)}
SEGNAPOSTO = ("[?]", "[da completare]")
BLOCCHI = {"p", "li", "h1", "h2", "h3", "h4", "td", "th", "tr", "div", "section", "nav", "ul", "ol", "table",
           "main", "header", "footer", "thead", "tbody", "br"}
# I tag che contano per la parità it/en (controllo 8).
TAG_STRUTTURA = {"h1", "h2", "h3", "h4", "p", "ul", "ol", "li", "table", "section", "picture", "img", "a", "nav",
                 "details", "summary", "form"}
LIMITE_HOME = 1024 * 1024

ED_IT = ("Nerina è pubblicata con il nome Nerina Devs. Chi è il titolare del trattamento è scritto nell'informativa.")
ED_EN = "Nerina is published under the name Nerina Devs. The data controller is named in the privacy policy."
# Passo 4, in testo semplice: le frasi senza nome che ogni sorgente deve avere una volta sola (vedi NOME in
# costruisci.py). Tutto il testo di <main> deve restare identico a quello del sorgente.
ATTESI = {
    "contatti/index.html": [
        ED_IT + " Nel pilota Nerina è gestita da una persona fisica, non da una società, a Erbusco (BS).",
        "il punto di contatto è il responsabile della sicurezza dei minori,"],
    "elimina-account/index.html": [ED_IT],
    "sicurezza-minori/index.html": [ED_IT, "è il responsabile della sicurezza dei minori di Nerina."],
    "en/contact/index.html": [
        ED_EN + " During the pilot Nerina is run by a private individual, not a company, in Erbusco (BS), Italy.",
        "the point of contact is the child safety officer,"],
    "en/delete-account/index.html": [ED_EN],
    "en/child-safety/index.html": [ED_EN, "is Nerina's child safety officer."],
    "termini/index.html": ["(vedi l'Informativa)."],
}

# Coppie testo/sfondo del tema Recanati. Tutte devono stare ≥ 4,5:1 nei due modi.
COPPIE = [
    ("inchiostro", "carta", "testo, titoli e collegamenti"), ("inchiostro", "carta-alta", "tabelle, riquadro Bozza"),
    ("inchiostro-2", "carta", "testo secondario e lingua non scelta"), ("inchiostro-2", "carta-alta", "note"),
    ("inchiostro-3", "carta", "note"), ("inchiostro-3", "carta-alta", "note nelle tabelle"),
    ("carta", "inchiostro", "testo su fondo scuro"),
    ("carta", "salvia", "testo dei pulsanti pieni (lavoro 01 del 5/12)"),
]

# 20: i sei gettoni del sito (note-code\identita-v1: accesso\kit.md §1; Recanati scuro da allegato-identita-v1.md §1).
GETTONI_KIT = {
    "chiaro": dict(carta="#f8f1e6", carta_alta="#fffaf2", inchiostro="#23170f", inchiostro_2="#5c4b40",
                   inchiostro_3="#6f5f53", salvia="#a4432a"),
    "scuro": dict(carta="#1a120d", carta_alta="#251a14", inchiostro="#f1e8de", inchiostro_2="#c2b3a6",
                  inchiostro_3="#a19385", salvia="#e48a68"),
}
MARCHIO_LARGHEZZE = (360, 900, 1500)

# §5 delle specifiche: parole vietate nel testo visibile delle due pagine nuove. «parole» = parole intere,
# «radici» = sottostringhe, tutto senza maiuscole.
VIETATE_PAROLE = ["cv", "cvs", "job", "jobs", "hire", "hires", "hired", "love", "loves", "best", "match", "matches", "smart"]  # [I lavoro 12] con i plurali
VIETATE_RADICI = [
    # D-FM
    "lavoro", "lavori", "assun", "candidat", "curriculum", "colloqui", "hiring", "recruit", "career", "résumé",
    # D-ET
    "partner", "relazion", "incontri", "dating", "amore",
    # grido AI
    "rivoluzion", "potenziat", "intelligente", "ai-powered", "powered by", "futuro", "future", "magic", "magia",
    # promesse
    "garant", "guarantee", "sicuro al 100", "anonim", "anonymous", "gratis per sempre", "free forever", "migliore",
    "n. 1", "#1",
    # slogan bocciati
    "persone vere, vicino a te", "nessun feed da scorrere", "il social network che unisce le persone",
]


class Estrattore(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.dentro_main = 0
        self.svg = 0
        self.testo = []          # testo di <main>
        self.corpo = []          # testo visibile di tutta la pagina (body, senza svg)
        self.ids = set()
        self.link = []           # (tag, attributo, valore)
        self.n_script = 0
        self.n_style = 0         # <style> e attributi style=
        self.in_json = False
        self.json = []
        self.noindex = False
        self.bozza = False
        self.lang = None
        self.titolo = ""
        self.in_titolo = False
        self.descrizione = ""
        self.alternate = []      # (hreflang, href) dei <link rel=alternate>
        self.fogli = []          # href dei fogli di stile
        self.icone = []          # href delle icone
        self.titoli = []         # (livello, testo)
        self._titolo_corrente = None
        self._dopo_titolo = None
        self.dopo_titolo = {}    # indice del titolo -> primo testo che lo segue
        self.immagini = []       # attributi di ogni <img>
        self.sorgenti_img = []   # attributi di ogni <source>
        self.picture = 0
        self.main_id = None
        self.main_tag = []       # tag di struttura dentro <main>
        self.anchor = []         # (href, testo, hreflang)
        self._a = None
        self.lingua = []         # anchor dentro nav di lingua: (hreflang, href)
        self._nav_lingua = 0
        self.primo_link = None
        self.in_body = False
        self.nascosto = 0        # dentro script/style
        self.generato = 0        # dentro <nav class="indice-generato"> (lavoro 13: indice fatto dai titoli, non testo legale)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        if "style" in a:
            self.n_style += 1
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "body":
            self.in_body = True
        if tag == "title":
            self.in_titolo = True
        if a.get("class") == "bozza-pagina":
            self.bozza = True
        if tag == "style":
            self.n_style += 1
            self.nascosto += 1
        if tag == "script":
            self.nascosto += 1
            if a.get("type") == "application/json" and "src" not in a:
                self.in_json = True
                self.json.append("")
            self.n_script += 1
        if tag == "meta":
            if a.get("name") == "robots" and "noindex" in (a.get("content") or ""):
                self.noindex = True
            if a.get("name") == "description":
                self.descrizione = a.get("content") or ""
        if tag == "link":
            rel = (a.get("rel") or "").lower()
            if rel == "alternate" and "hreflang" in a:
                self.alternate.append((a["hreflang"], a.get("href", "")))
            if rel == "stylesheet":
                self.fogli.append(a.get("href", ""))
            if "icon" in rel:
                self.icone.append(a.get("href", ""))
        for k in ("src", "href", "srcset", "poster", "data"):
            if k in a:
                self.link.append((tag, k, a[k]))
        if tag == "svg":
            self.svg += 1
        if tag == "main":
            self.dentro_main += 1
            self.main_id = a.get("id")
        if tag == "picture":
            self.picture += 1
        if tag == "img":
            self.immagini.append(a)
        if tag == "source":
            self.sorgenti_img.append(a)
        if tag == "nav" and any(s in (a.get("aria-label") or "") for s in ("Lingua", "Language")):
            self._nav_lingua += 1
        if tag == "a":
            self._a = [a.get("href", ""), "", a.get("hreflang")]
            if self.in_body and self.primo_link is None:
                self.primo_link = a.get("href", "")
            if self._nav_lingua and "hreflang" in a:
                self.lingua.append((a["hreflang"], a.get("href", "")))
        if re.fullmatch(r"h[1-6]", tag):
            self._titolo_corrente = [int(tag[1]), ""]
        if tag == "nav" and "indice-generato" in (a.get("class") or "").split():
            self.generato += 1
        if self.dentro_main and tag in TAG_STRUTTURA:
            self.main_tag.append(tag)
        if self.dentro_main and tag in BLOCCHI:
            self.testo.append(" ")
        if self.in_body and tag in BLOCCHI:
            self.corpo.append(" ")

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_titolo = False
        if tag in ("script", "style"):
            self.nascosto -= 1
            self.in_json = False
        if tag == "svg":
            self.svg -= 1
        if tag == "picture":
            self.picture -= 1
        if tag == "nav" and self._nav_lingua:
            self._nav_lingua -= 1
        if tag == "nav" and self.generato:
            self.generato -= 1
        if tag == "a" and self._a:
            self.anchor.append(tuple(self._a))
            self._a = None
        if re.fullmatch(r"h[1-6]", tag) and self._titolo_corrente:
            self.titoli.append((self._titolo_corrente[0], " ".join(self._titolo_corrente[1].split())))
            self._dopo_titolo = len(self.titoli) - 1
            self._titolo_corrente = None
        if self.dentro_main and tag in BLOCCHI:
            self.testo.append(" ")
        if self.in_body and tag in BLOCCHI:
            self.corpo.append(" ")
        if tag == "main":
            self.dentro_main -= 1

    def handle_data(self, d):
        if self.in_json:
            self.json[-1] += d
            return
        if self.in_titolo:
            self.titolo += d
        if self.nascosto or self.svg:
            return
        if self._titolo_corrente is not None:
            self._titolo_corrente[1] += d
        if self._a is not None:
            self._a[1] += d
        if self._dopo_titolo is not None and d.strip():
            self.dopo_titolo[self._dopo_titolo] = " ".join(d.split())
            self._dopo_titolo = None
        if self.dentro_main and not self.generato:
            self.testo.append(d)
        if self.in_body:
            self.corpo.append(d)


def leggi(testo):
    e = Estrattore()
    e.feed(testo)
    return e


class Sequenza(html.parser.HTMLParser):
    """Testo di <main> in ordine, con le immagini come «[[img SRC]]» e i collegamenti come «[[a HREF]]» (controllo 17).
    Conta anche gli elementi di modulo in tutta la pagina."""

    MODULO = {"form", "input", "button", "textarea", "select"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.dentro = 0
        self.parti = []
        self.moduli = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in self.MODULO:
            self.moduli += 1
        if tag == "main":
            self.dentro += 1
        if not self.dentro:
            return
        if tag == "img":
            self.parti.append(f" [[img {a.get('src', '')}]] ")
        elif tag == "a":
            self.parti.append(f" [[a {a.get('href', '')}]] ")
        elif tag in BLOCCHI:
            self.parti.append(" ")

    def handle_endtag(self, tag):
        if tag == "main":
            self.dentro -= 1
        if self.dentro and tag in BLOCCHI:
            self.parti.append(" ")

    def handle_data(self, d):
        if self.dentro:
            self.parti.append(d)


def sequenza(testo):
    s = Sequenza()
    s.feed(testo)
    return normalizza("".join(s.parti)), s.moduli


def normalizza(t):
    t = t.replace("’", "'").replace("‘", "'")
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r" · ", " ", t)
    return t


def luminanza(esa):
    esa = esa.lstrip("#")
    r, g, b = (int(esa[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contrasto(a, b):
    la, lb = sorted((luminanza(a), luminanza(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def file_di(percorso):
    if percorso.endswith("/") or percorso == "":
        return RADICE / percorso.lstrip("/") / "index.html"
    f = RADICE / percorso.lstrip("/")
    return f / "index.html" if f.is_dir() else f


def url_di(p):
    """Indirizzo di una pagina dal suo file: 'en/business/index.html' → '/en/business/'."""
    return "/" + p.removesuffix("index.html")


def solo_percorso(href):
    u = urlparse(href)
    return u.path if u.netloc in ("", "nerina.eu", "www.nerina.eu") else href


def candidati_srcset(valore):
    """[(url, larghezza o None)] da un attributo srcset."""
    r = []
    for voce in valore.split(","):
        parti = voce.split()
        if parti:
            larg = int(parti[1][:-1]) if len(parti) > 1 and re.fullmatch(r"\d+w", parti[1]) else None
            r.append((parti[0], larg))
    return r


def testo_pagina(e):
    return normalizza("".join(e.corpo))


def dimensioni_webp(dati):
    """(larghezza, altezza) di un WebP (VP8, VP8L o VP8X), oppure None se il file non è un WebP."""
    if dati[:4] != b"RIFF" or dati[8:12] != b"WEBP":
        return None
    tipo = dati[12:16]
    if tipo == b"VP8X":
        return (int.from_bytes(dati[24:27], "little") + 1, int.from_bytes(dati[27:30], "little") + 1)
    if tipo == b"VP8 ":
        return (int.from_bytes(dati[26:28], "little") & 0x3FFF, int.from_bytes(dati[28:30], "little") & 0x3FFF)
    if tipo == b"VP8L":
        b = int.from_bytes(dati[21:25], "little")
        return ((b & 0x3FFF) + 1, ((b >> 14) & 0x3FFF) + 1)
    return None


SCENE = {720: 90 * 1024, 1320: 200 * 1024}
PESI_FONTE = (400, 600)
SOTTOINSIEMI_FONTE = ("latin", "latin-ext")


class Errori:
    def __init__(self):
        self.voci = []

    def __call__(self, n, messaggio):
        self.voci.append((n, f"[{n}] {messaggio}"))


LIMITE_CASA = 1_500_000
# (testo, fondo, dove): le coppie di sito-nuovo.css su fondo pieno. I colori si leggono dal foglio.
COPPIE_VETRINA = [
    ("inchiostro", "carta", "testo"), ("inchiostro", "bianco", "biglietti e foglie"), ("inchiostro", "sabbia", "testo"),
    ("terra", "carta", "collegamenti, «In arrivo»"), ("terra", "bianco", "collegamenti, «In arrivo»"),
    ("muto", "bianco", "etichette"), ("muto", "carta", "etichette"),
    ("bianco", "terra", "pulsanti"), ("bianco", "#8d3822", "pulsanti sotto il dito"), ("crema", "notte", "testo in fondo"),
    ("#7d6654", "carta", "esempio nella casella"),
]
# Soglia 3:1: cifre da 46 px (testo grande) e anello del fuoco. Su sabbia nessun testo piccolo è color terra.
COPPIE_GRANDI = [("#96391f", "sabbia", "numeri di «Come si comincia», 46 px"), ("terra", "sabbia", "anello del fuoco")]
PORTE_LEGALI = ["/informativa/", "/termini/", "/sicurezza-minori/", "/elimina-account/", "/contatti/"]


def controlla_vetrina(err, analisi, stampa_info, righe_contrasto):
    grezze = {}
    for p in VETRINA:
        if p not in analisi:
            err(23, f"manca la pagina {p}")
        else:
            grezze[p] = (RADICE / p).read_text(encoding="utf-8")
    css_f, js_f = RADICE / "sito-nuovo.css", RADICE / "sito-nuovo.js"
    for f in (css_f, js_f):
        if not f.exists():
            err(23, f"manca {f.name}")
    if len(grezze) != len(VETRINA) or not css_f.exists() or not js_f.exists():
        for n in (24, 25, 26, 27):
            err(n, "mancano le pagine nuove (rifare costruisci.py)")
        return
    css = re.sub(r"/\*.*?\*/", "", css_f.read_text(encoding="utf-8"), flags=re.S)
    js = js_f.read_text(encoding="utf-8")

    # 23. quello che vetrina.py ricava, script e file
    for percorso, testo in vetrina.file().items():
        if (RADICE / percorso).read_text(encoding="utf-8") != testo:
            err(23, f"{percorso} non è quello di strumenti/vetrina.py (rifare costruisci.py)")
    esiste = lambda u: (RADICE / u.lstrip("/")).is_file()
    for p, t in grezze.items():
        script = re.findall(r"<script\b([^>]*)>(.*?)</script>", t, re.S)
        attesi = [(' src="/sito-nuovo.js" defer', "")]
        dati = [d for a, d in script if a == ' type="application/json" id="elenco"']
        if [s for s in script if s[1] not in dati] != attesi or len(dati) != (1 if p == vetrina.FILE["mestieri"] else 0):
            err(23, f"{p}: script non ammessi")
        for d in dati:
            elenco = json.loads(d)
            for m in elenco["mestieri"]:
                if not esiste(f"/immagini/mestieri/{m[5]}.webp"):
                    err(23, f"{p}: manca il disegno di «{m[0]}»")
            nomi = [m[0] for m in elenco["mestieri"]]
            if len(set(nomi)) != len(nomi) or not set(elenco["prese"]) <= set(nomi):
                err(23, f"{p}: mestieri ripetuti, o fra i primi otto uno che non c'è")
            senza_js = re.search(r"disegnati:</strong>(.*?)\.</p>", t, re.S)
            if not senza_js or len(senza_js.group(1).split(", ")) != len(nomi):
                err(23, f"{p}: l'elenco senza JavaScript non ha gli stessi mestieri")
        if "<form" in t:
            err(23, f"{p}: c'è un <form>")
        if re.search(r"""\son[a-z]+=|javascript:""", t):
            err(23, f"{p}: codice in linea")
        for u in re.findall(r'(?:src|srcset|data-viva)="([^"]+)"', t) + re.findall(r'<link[^>]* href="(/[^"]+)"', t):
            if not u.startswith("/") or not esiste(u):
                err(23, f"{p}: file mancante o indirizzo relativo {u}")
        for posto, posa in re.findall(r'data-paese="(\w+)" data-posa="(\w+)"', t):
            for u in (f"/immagini/paesaggi/{posto}.webp", f"/immagini/paesaggi/posatoio-{posa}.webp"):
                if not esiste(u):
                    err(23, f"{p}: manca {u}")
        ids = re.findall(r'\sid="([^"]+)"', t)
        if len(set(ids)) != len(ids):
            err(23, f"{p}: id ripetuti")
        for r in re.findall(r'aria-labelledby="([^"]+)"', t):
            if r not in ids:
                err(23, f"{p}: aria-labelledby verso {r}, che non c'è")
        if t.count('<a class="lingua" href="/en/" hreflang="en" lang="en" aria-label="English">') != 1:
            err(23, f"{p}: la bandiera non porta a /en/")
        altre = analisi[p].alternate
        if bool(altre) != (p == "index.html"):
            err(23, f"{p}: hreflang {altre} (solo la casa ha una pagina in inglese)")
    for u in re.findall(r"url\(([^)]+)\)", css):
        if not esiste(u.strip("'\"")):
            err(23, f"sito-nuovo.css: file mancante {u}")
    for vietato in ("http", "fetch(", "XMLHttpRequest", "sendBeacon", "WebSocket", "document.cookie", "localStorage",
                    "sessionStorage", "indexedDB", "import(", "eval(", "new Function", "innerHTML"):
        if vietato in js:
            err(23, f"sito-nuovo.js: «{vietato}»")

    # 24. porte legali, «Anteprima», «Oggi nell'app / In arrivo», niente store
    for p, t in grezze.items():
        piede = t[t.index("<footer"):]
        for u in PORTE_LEGALI:
            if f'<a href="{u}">' not in piede:
                err(24, f"{p}: in fondo manca {u}")
        for fig in re.findall(r'<figure class="schermata">(.*?)</figure>', t, re.S):
            if not re.search(r"<figcaption>Anteprima\. ", fig):
                err(24, f"{p}: schermata senza «Anteprima»")
        if "/immagini/schermate/" in t and len(re.findall(r"/immagini/schermate/", t)) != t.count("<figcaption>Anteprima. "):
            err(24, f"{p}: una schermata è fuori da <figure class=schermata>")
        for caso in re.findall(r'<section class="caso">(.*?)</section>', t, re.S):
            if not re.search(r'<p class="stato"><strong(?: class="arrivo")?>(?:Oggi nell’app|In arrivo):</strong>', caso):
                err(24, f"{p}: caso senza «Oggi nell'app» o «In arrivo»")
        for v in ("play.google", "apps.apple", "itunes"):
            if v in t:
                err(24, f"{p}: collegamento a uno store")
    for nome in ("casa", "mestieri"):
        if '<p class="avviso">Nerina è in prova' not in grezze[vetrina.FILE[nome]]:
            err(24, f"{vetrina.FILE[nome]}: manca la riga «Nerina è in prova»")
    for sel in (r"\.stato", r"\.schermata figcaption", r"\.avviso"):
        misure = [float(x) for x in re.findall(sel + r"[^{}]*\{[^}]*?font-size:([\d.]+)px", css)]
        if not misure or min(misure) < 16:
            err(24, f"sito-nuovo.css: {sel} sotto i 16 px, o senza misura ({misure})")

    # 25. frasi e testi legali
    testo = {p: testo_pagina(analisi[p]) for p in analisi}
    for nome, frase, legale, fonte in vetrina.FRASI_LEGALI:
        if normalizza(frase) not in testo[vetrina.FILE[nome]]:
            err(25, f"{vetrina.FILE[nome]}: non c'è «{frase}»")
        if normalizza(fonte) not in testo[f"{legale}/index.html"]:
            err(25, f"{legale}: non c'è più «{fonte[:60]}…»: rileggere la pagina {nome}")
    for p, t in grezze.items():
        for v in ("pubblicit", "non si compra", "abbonat", "sponsor"):
            if v in t.lower():
                err(25, f"{p}: «{v}» (del posto e della pubblicità il sito non parla: D-WG)")

    # 26. peso della casa. Si contano le immagini subito visibili, il passero animato e quelle che il browser prende in
    # anticipo mentre si è in cima: fino a «Che cosa gli dicono» compreso.
    casa = grezze["index.html"]
    inizio = casa[:casa.index('<section class="porte')]
    voci = {u for u in re.findall(r'<img[^>]* src="([^"]+)"', inizio)} | {"/immagini/passero.webp", "/favicon-32.png",
                                                                         "/caratteri/piazzolla.woff2"}
    peso = sum((RADICE / u.lstrip("/")).stat().st_size for u in voci if esiste(u))
    peso += sum(len(gzip.compress((RADICE / u).read_bytes(), 9)) for u in ("index.html", "sito-nuovo.css", "sito-nuovo.js"))
    stampa_info.append(f"peso della casa al primo caricamento: {peso / 1e6:.2f} MB (limite {LIMITE_CASA / 1e6:.1f})")
    if peso > LIMITE_CASA:
        err(26, f"la casa pesa {peso / 1e6:.2f} MB")
    for p, t in grezze.items():
        for img in re.findall(r"<img[^>]*>", t[t.index("</header>"):]):
            if 'loading="lazy"' not in img:
                err(26, f"{p}: immagine sotto la prima vista senza loading=lazy: {img[:80]}")
        for img in re.findall(r"<img[^>]*data-viva[^>]*>", t):
            if not re.search(r' src="[^"]+-fermo\.webp"', img):
                err(26, f"{p}: l'animazione non parte ferma: {img[:80]}")
        if re.search(r'(?<!-)src="[^"]*(?:/incisioni/[^"]*(?<!-fermo)|/passero|/passero-vola)\.webp"', t):
            err(26, f"{p}: un'animazione parte da sola")
    if "prefers-reduced-motion: reduce" not in js or "prefers-reduced-motion:reduce" not in css:
        err(26, "script o stile non guardano prefers-reduced-motion")
    if "html:not(.js) .solo-js{display:none}" not in css:
        err(26, "sito-nuovo.css: i comandi non spariscono senza JavaScript")

    # 27. contrasto
    colori = dict(re.findall(r"--([a-z]+):(#[0-9a-f]{6})", css))
    for soglia, fg, bg, uso in [(4.5, *x) for x in COPPIE_VETRINA] + [(3.0, *x) for x in COPPIE_GRANDI]:
        a, b = (c if c.startswith("#") else colori[c] for c in (fg, bg))
        if a not in css or b not in css:
            err(27, f"{fg} su {bg}: il colore non è più nel foglio")
        r = contrasto(a, b)
        righe_contrasto.append(f"vetrina {fg} su {bg} ({uso}): {r:.2f}")
        if r < soglia:
            err(27, f"vetrina: {fg} su {bg} = {r:.2f} < {soglia} ({uso})")
    if not re.search(r"\.inizio li::before\{[^}]*font-size:46px[^}]*color:#96391f", css):
        err(27, "sito-nuovo.css: i numeri di «Come si comincia» non sono più a 46 px")
    for p, t in grezze.items():
        for sez in re.findall(r'<section class="[^"]*\bsabbia\b[^"]*"[^>]*>(.*?)</section>', t, re.S):
            fuori = re.sub(r"<p\b.*?</p>|<a [^>]*><img.*?</a>", "", sez, flags=re.S)   # nei <p> i link sono inchiostro
            if 'class="arrivo"' in sez or "<a " in fuori:
                err(27, f"{p}: testo color terra su sabbia")


def main():
    err = Errori()
    pagine = sorted(p.relative_to(RADICE).as_posix() for p in RADICE.rglob("*.html") if ".git" not in p.parts)
    analisi = {p: leggi((RADICE / p).read_text(encoding="utf-8")) for p in pagine}
    pubblicate = [p for p in pagine if not p.startswith("sorgenti/")]
    stampa_info = []

    # 1. nome
    for p in pagine:
        if NOME.search((RADICE / p).read_text(encoding="utf-8")) and p not in CON_NOME:
            err(1, f"nome presente in {p}")
    for p in CON_NOME:
        if p not in analisi or not NOME.search((RADICE / p).read_text(encoding="utf-8")):
            err(1, f"nome assente in {p} (deve restare: art. 13 GDPR)")

    # 2. nessuno script, nessuno stile in linea, nessuna risorsa esterna
    SCRIPT_AMMESSO = ' src="/passero.js" defer'
    for p, e in analisi.items():
        if p in VETRINA:
            continue                                    # controllo 23
        script = re.findall(r"<script\b([^>]*)>(.*?)</script>", (RADICE / p).read_text(encoding="utf-8"), re.S)
        ammessi = [s for s in script if p in HOME and s == (SCRIPT_AMMESSO, "")]
        if len(script) != len(ammessi) or e.n_script != len(script) or len(ammessi) > 1:
            err(2, f"<script> in {p} (ammesso solo <script{SCRIPT_AMMESSO}></script> nelle home): {script!r:.120}")
    js = RADICE / "passero.js"
    if not js.exists():
        err(2, "manca passero.js")
    else:
        for vietato in ("http", "fetch(", "XMLHttpRequest", "sendBeacon", "WebSocket", "document.cookie", "localStorage",
                        "sessionStorage", "indexedDB", "import(", "eval(", "new Function"):
            if vietato in js.read_text(encoding="utf-8"):
                err(2, f"passero.js: «{vietato}» (niente rete, niente memoria del browser)")
    for p, e in analisi.items():       # [corretto il 26/12] prima guardava solo l'ultima pagina dell'elenco
        if p.startswith("sorgenti/"):
            continue
        if e.n_style:
            err(2, f"<style> o style= in {p}")
        for tag, k, v in e.link:
            if k == "srcset":
                continue
            u = urlparse(v)
            esterno = u.scheme in ("http", "https", "") and u.netloc not in ("", "nerina.eu", "www.nerina.eu")
            if tag == "a":
                continue   # i collegamenti testuali verso altri siti sono ammessi (controllo 15)
            if esterno or u.scheme not in ("", "http", "https", "data"):
                err(2, f"risorsa esterna in {p}: <{tag} {k}={v}>")
            elif u.netloc in ("nerina.eu", "www.nerina.eu") and tag != "link":
                err(2, f"risorsa assoluta in {p}: {v}")
    if (RADICE / "sito.js").exists():   # il file della v6
        err(2, "sito.js c'è ancora: il sito non ha JavaScript")
    for css in RADICE.rglob("*.css"):
        if ".git" in css.parts:
            continue
        t = css.read_text(encoding="utf-8")
        for m in re.finditer(r"@import|url\(\s*['\"]?(https?:)?//", t):
            err(2, f"{css.relative_to(RADICE)}: {m.group(0)} esterno")

    # 3. collegamenti interni, immagini e ancore
    for p, e in analisi.items():
        for tag, k, v in e.link:
            if k == "srcset":
                for url, _ in candidati_srcset(v):
                    if url.startswith("/") and not (RADICE / url.lstrip("/").split("?")[0]).exists():
                        err(3, f"{p}: file mancante {url}")
                continue
            if k == "src" and v.startswith("/") and not (RADICE / v.lstrip("/").split("?")[0]).exists():
                err(3, f"{p}: file mancante {v}")
            if k != "href":
                continue
            if p.startswith("sorgenti/") and tag == "link" and v.endswith(".css"):
                continue        # le copie in sorgenti/ sono l'esportazione del prototipo: del <head> si legge altro
            u = urlparse(v)
            if u.scheme in ("mailto", "tel"):
                continue
            if u.netloc and u.netloc not in ("nerina.eu", "www.nerina.eu"):
                continue
            if u.path:
                dest = file_di(u.path) if u.path.startswith("/") else file_di(str((pathlib.Path("/" + p).parent / u.path)))
            else:
                dest = RADICE / p
            if not dest.exists():
                err(3, f"{p}: collegamento rotto {v}")
                continue
            if u.fragment and dest.suffix == ".html":
                ids = analisi.get(dest.relative_to(RADICE).as_posix()) or leggi(dest.read_text(encoding="utf-8"))
                if u.fragment not in ids.ids:
                    err(3, f"{p}: ancora mancante {v}")

    # 4. noindex = sorgenti legali + 404 + «Per le aziende»
    for p in PAGINE_LEGALI:
        for q in (p, SORGENTI + p):
            if q not in analisi:
                err(4, f"manca {q}")
    atteso_noindex = {p for p in PAGINE_LEGALI if SORGENTI + p in analisi and analisi[SORGENTI + p].noindex}
    atteso_noindex.add("404.html")
    if config.AZIENDE_NOINDEX:
        atteso_noindex.update(AZIENDE)
    for p in pubblicate:
        if analisi[p].noindex != (p in atteso_noindex):
            err(4, f"{p}: noindex={analisi[p].noindex}, atteso {p in atteso_noindex}")
    for p, e in analisi.items():
        if p != "404.html" and any(s in normalizza("".join(e.testo)) for s in SEGNAPOSTO) and not e.noindex:
            err(4, f"{p}: ha un segnaposto ma non il noindex")
    if "404.html" not in analisi:
        err(4, "manca 404.html")

    # 5. testo visibile
    for p in HOME + ATTESA:
        if p not in analisi:
            err(5, f"manca {p}")
            continue
        lg = 1 if p.startswith("en/") else 0
        c = re.search(r'<footer class="piede piede-corto"><nav aria-label="[^"]+"><ul>((?:<li>.*?</li>)+)</ul></nav></footer>',
                      (RADICE / p).read_text(encoding="utf-8"), re.S)
        voci = re.findall(r'<li><a href="([^"]+)"[^>]*>([^<]+)</a></li>', c.group(1)) if c else []
        attese = [(h, html.escape(x, quote=True)) for h, x in testi.PIEDE_CORTO[lg]]
        if voci != attese:
            err(5, f"{p}: piè di pagina {voci}, atteso solo il piè corto {attese}")
        if (RADICE / p).read_text(encoding="utf-8").count("<footer") != 1:
            err(5, f"{p}: più di un piè di pagina")
        for riga in (ED_IT, ED_EN):
            if riga in testo_pagina(analisi[p]):
                err(5, f"{p}: nel piè corto non va la riga «{riga[:40]}…»")
    for p in PAGINE_LEGALI:
        if p not in analisi or SORGENTI + p not in analisi:
            continue                                    # già segnalato dal controllo 4
        prima = normalizza("".join(analisi[SORGENTI + p].testo))
        for frase in ATTESI.get(p, []):
            if prima.count(frase) != 1:
                err(5, f"{SORGENTI}{p}: frase attesa trovata {prima.count(frase)} volte: {frase[:60]}…")
        ora = normalizza("".join(analisi[p].testo))
        if prima != ora:
            i = next((k for k in range(min(len(prima), len(ora))) if prima[k] != ora[k]), min(len(prima), len(ora)))
            err(5, f"{p}: testo diverso dal carattere {i}: sorgente «…{prima[max(0,i-40):i+60]}» "
                   f"pagina «…{ora[max(0,i-40):i+60]}»")

    # 6. contrasto (gettoni Recanati)
    righe_contrasto = []
    for modo in ("chiaro", "scuro"):
        tema = {k.replace("_", "-"): v for k, v in gettoni.RECANATI[modo].items()}
        for fg, bg, uso in COPPIE:
            r = contrasto(tema[fg], tema[bg])
            righe_contrasto.append(f"recanati {modo:6} {fg} su {bg} ({uso}): {r:.2f}")
            if r < 4.5:
                err(6, f"recanati {modo}: {fg} {tema[fg]} su {bg} {tema[bg]} = {r:.2f} < 4,5 ({uso})")
        r = contrasto(tema["inchiostro"], tema["carta"])
        if r < 3:
            err(6, f"recanati {modo}: anello di focus {r:.2f} < 3")

    # 7. lingua e hreflang
    for p in pubblicate:
        e = analisi[p]
        atteso = "en" if p.startswith("en/") else "it"
        if e.lang != atteso:
            err(7, f"{p}: <html lang={e.lang}>, atteso {atteso}")
        if p == "404.html":
            continue
        sorella = SORELLA.get(p)
        if not sorella:
            continue                                    # pagine che non hanno una sorella (v6: funzioni)
        url_it = url_di(p if atteso == "it" else sorella)
        url_en = url_di(sorella if atteso == "it" else p)
        alt = {h: solo_percorso(href) for h, href in e.alternate}
        for h, url in (("it", url_it), ("en", url_en), ("x-default", url_it)):
            if alt.get(h) != url:
                err(7, f"{p}: hreflang {h} = {alt.get(h)!r}, atteso {url!r}")
        if p in VETRINA:
            continue                                    # la bandiera delle pagine nuove: controllo 23
        # Lavoro 01 del 5/12: ogni selettore (testata e piè di pagina) è una bandiera sola, verso l'altra lingua.
        altra, url_altra = ("en", url_en) if atteso == "it" else ("it", url_it)
        navi = re.findall(r'<nav class="lingua[^"]*" aria-label="Lingua · Language">(.*?)</nav>',
                          (RADICE / p).read_text(encoding="utf-8"), re.S)
        if not navi:
            err(7, f"{p}: nessun selettore di lingua")
        for nav in navi:
            a = re.findall(r'<a href="([^"]+)" hreflang="([^"]+)" lang="([^"]+)" aria-label="([^"]+)">(.*?)</a>', nav, re.S)
            if len(a) != 1 or nav.count("<a ") != 1:
                err(7, f"{p}: il selettore deve avere un solo collegamento (la bandiera dell'altra lingua): {nav[:80]!r}")
                continue
            href, hl, lg_, nome, dentro = a[0]
            if (solo_percorso(href), hl, lg_, nome) != (url_altra, altra, altra, testi.LINGUE[altra]):
                err(7, f"{p}: bandiera ({href}, {hl}, {nome}), attesa ({url_altra}, {altra}, {testi.LINGUE[altra]})")
            if re.sub(r"<svg\b.*?</svg>", "", dentro, flags=re.S).strip():
                err(7, f"{p}: accanto alla bandiera c'è del testo (niente sigle IT / EN)")
        if sorella not in analisi:
            err(7, f"{p}: manca la pagina sorella {sorella}")
    for p in NUOVE:
        if p not in analisi:
            err(7, f"manca la pagina {p}")

    # 8. parità it/en delle due pagine nuove
    for it, en in (tuple(ATTESA), ("aziende/index.html", "en/business/index.html")):
        if it not in analisi or en not in analisi:
            err(8, f"manca {it if it not in analisi else en}")
            continue
        a, b = analisi[it], analisi[en]
        if a.main_tag != b.main_tag:
            i = next((k for k in range(min(len(a.main_tag), len(b.main_tag))) if a.main_tag[k] != b.main_tag[k]),
                     min(len(a.main_tag), len(b.main_tag)))
            err(8, f"{it} e {en}: blocchi diversi dal n. {i} ({a.main_tag[i:i+3]} contro {b.main_tag[i:i+3]})")
        if [l for l, _ in a.titoli] != [l for l, _ in b.titoli]:
            err(8, f"{it} e {en}: livelli dei titoli diversi")

    # 9. parole vietate
    for p in NUOVE:
        if p not in analisi:
            err(9, f"manca la pagina {p}")
            continue
        e = analisi[p]
        t = (testo_pagina(e) + " " + normalizza(e.titolo) + " " + normalizza(e.descrizione) + " "
             + " ".join(i.get("alt", "") for i in e.immagini)).lower()
        for w in VIETATE_PAROLE:
            if re.search(rf"(?<![\w-]){re.escape(w)}(?![\w-])", t):
                err(9, f"{p}: parola vietata «{w}»")
        for r in VIETATE_RADICI:
            if r in t:
                err(9, f"{p}: parola vietata «{r}»")
        if "!" in t:
            err(9, f"{p}: punto esclamativo")
        ia = "artificial intelligence" if p.startswith("en/") else "intelligenza artificiale"
        if testo_pagina(e).lower().count(ia) > 1:
            err(9, f"{p}: «{ia}» più di una volta")

    # 10. frasi con sigla e affermazioni.json
    aff_file = RADICE / "strumenti" / "affermazioni.json"
    aff = {}
    if not aff_file.exists():
        err(10, "manca strumenti/affermazioni.json (lo scrive il lavoro 09)")
    else:
        try:
            aff = json.loads(aff_file.read_text(encoding="utf-8"))
        except ValueError as ex:
            err(10, f"affermazioni.json non è JSON valido ({ex})")
    sigle_tutte = sorted({s for sigle, _, _ in testi.FRASI_CON_SIGLA for s in sigle if s not in ("A3a", "A3b")}
                         | {"A3a", "A3b"})
    if aff:
        for s in sigle_tutte:
            stato = (aff.get(s) or {}).get("stato")
            if stato not in ("vera", "falsa", "non trovata"):
                err(10, f"affermazioni.json: la sigla {s} non c'è o ha uno stato non valido ({stato!r})")
            # «vera» e «falsa» si dicono solo con file e riga del prototipo (spec §6).
            dove = str((aff.get(s) or {}).get("dove") or "")
            if stato in ("vera", "falsa") and not re.search(r"[\w./-]+:\d+", dove):
                err(10, f"affermazioni.json: {s} è {stato!r} senza file:riga in «dove» ({dove!r})")
        # A8 (§A.2, §6): valore dell'ambiente di pubblicazione e valore di partenza del profilo pilota.
        a8 = aff.get("A8") or {}
        for chiave in ("pubblicazione", "partenza"):
            if not str(a8.get(chiave) or "").strip():
                err(10, f"affermazioni.json: A8 senza «{chiave}» (valore di ISCRIZIONE)")
        # config.SENSALE sceglie la variante della riga «Il passero torna»: quella scelta dev'essere `vera` anche prima
        # che la home esista (lavoro 09).
        scelta = "A3a" if config.SENSALE else "A3b"
        if (aff.get(scelta) or {}).get("stato") != "vera":
            err(10, f"config.SENSALE = {config.SENSALE} sceglie {scelta}, che è {(aff.get(scelta) or {}).get('stato')!r}")
    variante_non_ammessa = "A3a" if not config.SENSALE else "A3b"
    for p in NUOVE + VETRINA:
        if p not in analisi:
            err(10, f"manca la pagina {p}")
            continue
        # Lavoro 11: anche il <title> e la descrizione (meta) affermano qualcosa: le frasi con sigla valgono pure lì.
        e = analisi[p]
        t = " | ".join((testo_pagina(e), normalizza(e.titolo), normalizza(e.descrizione)))
        lingua = 1 if p.startswith("en/") else 0
        for sigle, it_, en_ in testi.FRASI_CON_SIGLA:
            frase = normalizza((it_, en_)[lingua])
            if frase not in t:
                continue
            if variante_non_ammessa in sigle:
                err(10, f"{p}: la frase {variante_non_ammessa} non va bene con SENSALE={config.SENSALE}")
            for s in sigle:
                stato = (aff.get(s) or {}).get("stato")
                if stato != "vera":
                    err(10, f"{p}: frase con sigla {s} ma lo stato è {stato!r}: «{frase[:50]}…»")

    # 11. «Per le aziende» senza tabella di prezzi (§A.4)
    if config.PREZZI_AZIENDE != "personalizzato":
        err(11, f"config.PREZZI_AZIENDE = {config.PREZZI_AZIENDE!r}: il controllo conosce solo «personalizzato»")
    b9 = [f for s, i, en in testi.FRASI_CON_SIGLA for f in [(i, en)] if s == ("B9",)][0]
    for p in AZIENDE:
        if p not in analisi:
            err(11, f"manca la pagina {p}")
            continue
        e, lingua = analisi[p], (1 if p.startswith("en/") else 0)
        t = testo_pagina(e)
        if normalizza(b9[lingua]) not in t:
            err(11, f"{p}: manca l'avviso B9")
        if normalizza(testi.PREZZO_PERSONALIZZATO[lingua]) not in t:
            err(11, f"{p}: manca la frase del prezzo personalizzato")
        if "€" in t or "€" in e.titolo or "€" in e.descrizione:
            err(11, f"{p}: c'è un «€»")
        if "table" in e.main_tag:
            err(11, f"{p}: c'è una tabella")
        titolo_prezzi, etichetta = ("Prezzi", "Bozza") if lingua == 0 else ("Prices", "Draft")
        idx = [k for k, (lv, tx) in enumerate(e.titoli) if lv == 2 and tx.startswith(titolo_prezzi)]
        if not idx:
            err(11, f"{p}: manca il titolo «{titolo_prezzi}»")
        else:
            k = idx[0]
            nel_titolo = etichetta in e.titoli[k][1].split()
            subito_dopo = e.dopo_titolo.get(k) == etichetta
            if not (nel_titolo or subito_dopo):
                err(11, f"{p}: l'etichetta «{etichetta}» non è accanto al titolo «{titolo_prezzi}»")

    # 12. niente accesso all'app; Google Play solo dal pulsante «Accedi» (lavoro 01 del 5/12)
    senza_app = not config.APP_WEB
    PLAY = f"https://play.google.com/store/apps/details?id={config.PLAY_ID}"
    for p, e in analisi.items():
        for tag, k, v in e.link:
            if k != "href":
                continue
            if senza_app and re.search(r"(^|/)(accedi|registrati)(/|$|\?|#)", urlparse(v).path):
                err(12, f"{p}: href verso l'app ({v}) con APP_WEB vuoto")
            if "play.google.com" in v and (p not in HOME or v != PLAY):
                err(12, f"{p}: href a Google Play ({v}): ammesso solo «Accedi» delle home, {PLAY}")
        if not config.PLAY_PUBBLICA and any("play.google" in (i.get("src") or "") or "badge" in (i.get("src") or "")
                                            for i in e.immagini):
            err(12, f"{p}: badge di Google Play con PLAY_PUBBLICA False")
    for p in HOME:
        if p not in analisi:
            err(12, f"manca la pagina {p}")
            continue
        lg = 1 if p.startswith("en/") else 0
        pulsanti = [(href, " ".join(tx.split())) for href, tx, _ in analisi[p].anchor]
        voluti = [(PLAY, testi.HOME["accedi"][lg]), (testi.HOME["iscriviti_href"][lg], testi.HOME["iscriviti"][lg])]
        for v in voluti:
            if pulsanti.count(v) != 1:
                err(12, f"{p}: pulsante {v[1]!r} → {v[0]} trovato {pulsanti.count(v)} volte, atteso 1")
            elif not re.search(rf'<a class="pulsante[^"]*" href="{re.escape(v[0])}">', (RADICE / p).read_text(encoding="utf-8")):
                err(12, f"{p}: {v[1]!r} non è un pulsante (class=pulsante)")

    # 13. struttura accessibile
    for p in pubblicate:
        e = analisi[p]
        livelli = [lv for lv, _ in e.titoli]
        if livelli.count(1) != 1:
            err(13, f"{p}: {livelli.count(1)} titoli <h1>, atteso 1")
        prec = 0
        for lv, tx in e.titoli:
            if lv > prec + 1:
                err(13, f"{p}: salto di titolo h{prec} → h{lv} («{tx[:40]}»)")
            prec = lv
        if e.primo_link != "#contenuto":
            err(13, f"{p}: il primo collegamento non è «Vai al contenuto» (#contenuto): {e.primo_link!r}")
        if e.main_id != "contenuto":
            err(13, f"{p}: <main> senza id=\"contenuto\" ({e.main_id!r})")
        for img in e.immagini:
            if "alt" not in img:
                err(13, f"{p}: <img> senza alt ({img.get('src')})")
            if not img.get("width") or not img.get("height"):
                err(13, f"{p}: <img> senza width e height ({img.get('src')})")
    css_sito = RADICE / "sito.css"
    if not css_sito.exists():
        err(13, "manca sito.css")
    else:
        css = css_sito.read_text(encoding="utf-8")
        if ":focus-visible" not in css:
            err(13, "sito.css: manca :focus-visible")
        if not re.search(r"(^|[}\s,])a\s*(,|\{|:)", css) or not re.search(r"(^|[}\s,])a\s*\{[^}]*text-decoration", css):
            err(13, "sito.css: nessuna regola per i collegamenti con text-decoration (devono essere sottolineati)")
        for m in re.finditer(r"([^{}]+)\{([^}]*)\}", css):
            if re.search(r"text-decoration\s*:\s*none", m.group(2)):
                for sel in m.group(1).split(","):
                    if re.fullmatch(r"\s*(main |footer |p |li )?a(:[a-z-]+)?\s*", sel.strip() + " "):
                        err(13, f"sito.css: collegamenti senza sottolineatura ({sel.strip()})")

    # 14. peso della home al primo caricamento (lavoro 01 del 5/12): testi compressi con gzip, immagini e caratteri così
    def gz(f):
        return len(gzip.compress(f.read_bytes(), 9))
    css_testo = (RADICE / "sito.css").read_text(encoding="utf-8") if (RADICE / "sito.css").exists() else ""
    sfondi = {modo: [u for u in re.findall(r'url\("?(/immagini/[^")]+)"?\)', css_testo) if f"-{modo}." in u or
                     (modo == "chiaro" and "carta-sfondo" in u) or (modo == "scuro" and "lavagna-sfondo" in u)]
              for modo in ("chiaro", "scuro")}
    for modo, lista in sfondi.items():
        if not any("/immagini/scena/" in u for u in lista) or not any("/immagini/carta/" in u for u in lista):
            err(14, f"sito.css: per il modo {modo} mancano scena o carta tra gli sfondi ({lista})")
    for p in HOME:
        if p not in analisi:
            err(14, f"manca la pagina {p}")
            continue
        e = analisi[p]
        parti_peso = [("html", (RADICE / p).stat().st_size, gz(RADICE / p))]
        css_letti = []
        for href in e.fogli:
            f = RADICE / href.lstrip("/")
            if f.exists():
                css_letti.append(f)
                parti_peso.append((href, f.stat().st_size, gz(f)))
        for f in css_letti:
            for blocco in re.findall(r"@font-face\s*\{(.*?)\}", f.read_text(encoding="utf-8"), re.S):
                rng = re.search(r"unicode-range\s*:\s*([^;]+)", blocco)
                if rng and "U+0000" not in rng.group(1).upper():
                    continue                            # latin-ext e altri: non servono a italiano e inglese
                for u in re.findall(r"url\(\s*['\"]?([^'\")]+)", blocco):
                    g = RADICE / u.lstrip("/")
                    if g.exists():
                        parti_peso.append((u, g.stat().st_size, g.stat().st_size))
        for tag, k, v in e.link:
            if tag == "script" and k == "src" and (RADICE / v.lstrip("/")).exists():
                g = RADICE / v.lstrip("/")
                parti_peso.append((v, g.stat().st_size, gz(g)))
        for href in e.icone:
            g = RADICE / href.lstrip("/")
            if g.exists():
                parti_peso.append((href, g.stat().st_size, g.stat().st_size))
        per_modo = {}
        for modo, lista in sfondi.items():
            fs = [RADICE / u.lstrip("/") for u in lista if (RADICE / u.lstrip("/")).exists()]
            per_modo[modo] = (sum(f.stat().st_size for f in fs),
                              sum(gz(f) if f.suffix == ".svg" else f.stat().st_size for f in fs))
        modo = max(per_modo, key=lambda m: per_modo[m][1])
        parti_peso.append((f"sfondi ({modo}, il modo più pesante)", *per_modo[modo]))
        crudo, trasferito = sum(s for _, s, _ in parti_peso), sum(z for _, _, z in parti_peso)
        stampa_info.append(f"peso di {p}: {trasferito / 1024:.0f} KB trasferiti, {crudo / 1024:.0f} KB senza compressione "
                           f"(limite {LIMITE_HOME // 1024} KB trasferiti) — "
                           + ", ".join(f"{n} {s / 1024:.0f}/{z / 1024:.0f}" for n, s, z in parti_peso))
        if trasferito > LIMITE_HOME:
            err(14, f"{p}: peso {trasferito / 1024:.0f} KB trasferiti > {LIMITE_HOME // 1024} KB")

    # 15. collegamenti esterni
    ammessi = set()
    for p in PAGINE_LEGALI:
        q = SORGENTI + p
        if q in analisi:
            for tag, k, v in analisi[q].link:
                if tag == "a" and k == "href" and urlparse(v).scheme in ("http", "https") and \
                        urlparse(v).netloc not in ("nerina.eu", "www.nerina.eu"):
                    ammessi.add(v)
    for p in pubblicate:
        for tag, k, v in analisi[p].link:
            if tag != "a" or k != "href":
                continue
            u = urlparse(v)
            if u.scheme == "mailto" or not u.netloc or u.netloc in ("nerina.eu", "www.nerina.eu"):
                continue
            if v.startswith("https://www.garanteprivacy.it") or v in ammessi or (p in HOME and v == PLAY) or (p in VETRINA and v == OSM):
                continue
            err(15, f"{p}: collegamento esterno non ammesso {v}")

    # 16. immagini e caratteri (lavoro 10)
    for modo in ("chiaro", "scuro"):
        rel = f"immagini/scena/recanati-{modo}.svg"
        f = RADICE / rel
        if not f.exists():
            err(16, f"manca la scena {rel}")
        else:
            s = f.read_text(encoding="utf-8")
            if not s.startswith('<svg xmlns="http://www.w3.org/2000/svg" viewBox="' + passero.VISTA + '"'):
                err(16, f"{rel}: il riquadro non è passero.VISTA ({passero.VISTA})")
            for vietato in ("<metadata", "c2pa", "var(", "<script", "<image", "<foreignObject", "@import"):
                if vietato in s:
                    err(16, f"{rel}: c'è «{vietato}»")
            if re.search(r'(?:href|src)="(?!#)', s) or re.search(r"url\((?!#)", s):
                err(16, f"{rel}: riferimento a un altro file")
            stampa_info.append(f"scena {rel}: {f.stat().st_size / 1024:.1f} KB, {len(gzip.compress(s.encode(), 9)) / 1024:.1f} KB con gzip")
        rel = f"immagini/carta/{'carta' if modo == 'chiaro' else 'lavagna'}-sfondo.webp"
        f = RADICE / rel
        dim = dimensioni_webp(f.read_bytes()) if f.exists() else None
        if dim != (645, 1398):
            err(16, f"{rel}: manca o non è il foglio 645 × 1398 dell'app ({dim})")
        else:
            stampa_info.append(f"carta {rel}: {dim[0]}×{dim[1]}, {f.stat().st_size / 1024:.1f} KB")
    for f in (RADICE / "immagini" / "scena").glob("*.webp"):
        err(16, f"immagini/scena/{f.name}: la scena WebP di prima non si usa più")
    for peso in PESI_FONTE:
        for sott in SOTTOINSIEMI_FONTE:
            rel = f"fonti/piazzolla-{peso}-{sott}.woff2"
            f = RADICE / rel
            if not f.exists():
                err(16, f"manca il carattere {rel}")
            elif f.read_bytes()[:4] != b"wOF2":
                err(16, f"{rel}: non è un woff2")
    licenza = RADICE / "fonti" / "LICENZA-piazzolla.txt"
    if not licenza.exists():
        err(16, "manca fonti/LICENZA-piazzolla.txt")
    else:
        lic = licenza.read_text(encoding="utf-8")
        if "SIL OPEN FONT LICENSE Version 1.1" not in lic or "Piazzolla Project Authors" not in lic:
            err(16, "fonti/LICENZA-piazzolla.txt: manca il testo della SIL OFL 1.1 o il copyright")
    css_fonti = RADICE / "fonti" / "fonti-v13.css"
    if not css_fonti.exists():
        err(16, "manca fonti/fonti-v13.css")
    else:
        css = css_fonti.read_text(encoding="utf-8")
        blocchi = re.findall(r"@font-face\s*\{(.*?)\}", css, re.S)
        visti = set()
        for b in blocchi:
            fam = re.search(r"font-family\s*:\s*['\"]?([^;'\"]+)", b)
            pe = re.search(r"font-weight\s*:\s*(\d+)", b)
            stile = re.search(r"font-style\s*:\s*(\w+)", b)
            if not fam or fam.group(1).strip() != "Piazzolla":
                err(16, "fonti-v13.css: un @font-face non è di Piazzolla")
            if not pe or int(pe.group(1)) not in PESI_FONTE:
                err(16, f"fonti-v13.css: peso non ammesso ({pe.group(1) if pe else 'assente'}); solo 400 e 600")
            if stile and stile.group(1) != "normal":
                err(16, "fonti-v13.css: niente corsivo")
            if not re.search(r"font-display\s*:\s*swap", b):
                err(16, "fonti-v13.css: manca font-display: swap")
            if not re.search(r"unicode-range\s*:", b):
                err(16, "fonti-v13.css: manca unicode-range")
            urls = re.findall(r"url\(\s*['\"]?([^'\")]+)", b)
            if len(urls) != 1 or not urls[0].startswith("/fonti/piazzolla-"):
                err(16, f"fonti-v13.css: sorgente non locale o non unica {urls}")
            for u in urls:
                if not (RADICE / u.lstrip("/")).exists():
                    err(16, f"fonti-v13.css: il file {u} non esiste")
                m = re.match(r"/fonti/piazzolla-(\d+)-([a-z-]+)\.woff2$", u)
                if m:
                    visti.add((int(m.group(1)), m.group(2)))
        atteso = {(w, s) for w in PESI_FONTE for s in SOTTOINSIEMI_FONTE}
        if visti != atteso:
            err(16, f"fonti-v13.css: @font-face trovati {sorted(visti)}, attesi {sorted(atteso)}")
        if re.search(r"@import|https?://|fonts\.googleapis", css):
            err(16, "fonti-v13.css: nessun @import e nessun indirizzo esterno")

    # 17. home (lavoro 01 del 5/12): scena col passero, scritta, riga A1, due pulsanti e nient'altro
    def vera(sigle):
        return bool(aff) and all((aff.get(s) or {}).get("stato") == "vera" for s in sigle)

    H = testi.HOME
    for p in HOME:
        if p not in analisi:
            err(17, f"manca la pagina {p}")
            continue
        lg = 1 if p.startswith("en/") else 0
        e = analisi[p]
        grezzo = (RADICE / p).read_text(encoding="utf-8")
        seq, moduli = sequenza(grezzo)
        if normalizza(e.titolo) != H["titolo"][lg]:
            err(17, f"{p}: <title> «{e.titolo}», atteso «{H['titolo'][lg]}»")
        h1 = [tx for lv, tx in e.titoli if lv == 1]
        if h1 != [H["h1"][lg]]:
            err(17, f"{p}: <h1> {h1}, atteso «{H['h1'][lg]}»")
        desc = " ".join(normalizza(v[1 + lg]) for v in testi.DESCRIZIONE_HOME if vera(v[0]))
        if normalizza(e.descrizione) != desc:
            err(17, f"{p}: descrizione «{e.descrizione}», attesa «{desc}» (solo le frasi vere)")
        if moduli:
            err(17, f"{p}: {moduli} elementi di modulo (§A.2: nessun modulo)")
        if [i for i in e.immagini if "/immagini/marchio-" in i.get("src", "")]:
            err(17, f"{p}: c'è il marchio: sopra l'illustrazione va solo la scritta, senza il passero del marchio")
        voluto = [H["h1"][lg]]
        ap = testi.frase_con_sigla(*H["apertura"])
        if vera(ap[0]):
            voluto.append(normalizza(ap[1 + lg]))
        voluto += [f"[[a {PLAY}]]", H["accedi"][lg], f"[[a {H['iscriviti_href'][lg]}]]", H["iscriviti"][lg]]
        if seq != " ".join(voluto):
            err(17, f"{p}: in <main> «{seq[:160]}», atteso solo «{' '.join(voluto)[:160]}»")
        pezzi = [f'<div class="scena" role="img" aria-label="{html.escape(H["alt_scena"][lg], quote=True)}">'
                 f'<svg id="passero" class="passero" viewBox="{passero.VISTA}" preserveAspectRatio="xMidYMid slice" '
                 'aria-hidden="true" focusable="false">', '<h1 class="scritta"><svg ', '<p class="apertura">',
                 '<p class="azioni">']
        pos = [grezzo.find(x) for x in pezzi]
        if -1 in pos[:2] + pos[3:] or pos[:2] + pos[3:] != sorted(pos[:2] + pos[3:]):
            err(17, f"{p}: ordine o forma di scena, scritta e pulsanti ({pos})")
        if "scena" in css_testo and not re.search(r'\.scena\s*\{[^}]*url\("/immagini/scena/recanati-chiaro\.svg"\)', css_testo):
            err(17, "sito.css: la scena chiara non è lo sfondo di .scena")
        if not re.search(r'prefers-color-scheme: dark\)\s*\{\s*\.scena\s*\{[^}]*recanati-scuro\.svg', css_testo):
            err(17, "sito.css: la scena scura non è lo sfondo di .scena nel tema scuro")
        prima = ([H["play"][lg], H["aziende"][lg], H["attesa_testo"][lg], H["attesa_nota"][lg]] +
                 [tit[lg] for tit, _ in H["righe"]] + [testi.frase_con_sigla(*H["stato"])[1 + lg]])
        for x in prima:
            if normalizza(x) in seq:
                err(17, f"{p}: c'è ancora «{x[:50]}» (sotto l'illustrazione solo una riga e due pulsanti)")

    # 18. «Per le aziende» (lavoro 12, §4.3-4.4, §A.4): titolo, h1, descrizione, ordine, frasi non vere fuori col titolo
    A = testi.AZIENDE
    for p in AZIENDE:
        if p not in analisi:
            err(18, f"manca la pagina {p}")
            continue
        lg = 1 if p.startswith("en/") else 0
        e = analisi[p]
        seq, moduli = sequenza((RADICE / p).read_text(encoding="utf-8"))
        if normalizza(e.titolo) != normalizza(A["titolo"][lg]):
            err(18, f"{p}: <title> «{e.titolo}», atteso «{A['titolo'][lg]}»")
        h1 = [tx for lv, tx in e.titoli if lv == 1]
        if h1 != [A["h1"][lg]]:
            err(18, f"{p}: <h1> {h1}, atteso «{A['h1'][lg]}»")
        desc = " ".join(normalizza(v[1 + lg]) for v in testi.DESCRIZIONE_AZIENDE if vera(v[0]))
        if normalizza(e.descrizione) != desc:
            err(18, f"{p}: descrizione «{e.descrizione}», attesa «{desc}» (solo le frasi vere)")
        if moduli:
            err(18, f"{p}: {moduli} elementi di modulo")
        if any("/immagini/scena/" in i.get("src", "") for i in e.immagini):
            err(18, f"{p}: la scena è solo della home")
        titoli_h2 = [tx for lv, tx in e.titoli if lv == 2]
        attesi, assenti = [], []
        ap = testi.frase_con_sigla(*A["apertura"])
        (attesi if vera(ap[0]) else assenti).append(normalizza(ap[1 + lg]))
        for (tit, voci) in A["elenchi"]:
            vive = [testi.frase_con_sigla(*s) for s in voci if vera(s)]
            morte = [testi.frase_con_sigla(*s) for s in voci if not vera(s)]
            assenti += [normalizza(v[1 + lg]) for v in morte]
            if vive:
                attesi.append(tit[lg])
                attesi += [normalizza(v[1 + lg]) for v in vive]
                if tit[lg] not in titoli_h2:
                    err(18, f"{p}: il titolo «{tit[lg]}» non è un <h2>")
            elif tit[lg] in [tx for _, tx in e.titoli]:
                err(18, f"{p}: il titolo «{tit[lg]}» c'è ma non resta nessuna voce vera")
        # «Prezzi» + etichetta, B9 e frase del prezzo (§A.4)
        titolo_prezzi = f"{A['prezzi_titolo'][lg]} {A['prezzi_etichetta'][lg]}"
        attesi += [titolo_prezzi, normalizza(testi.frase_con_sigla(*A["prezzi_sigle"])[1 + lg]),
                   normalizza(testi.PREZZO_PERSONALIZZATO[lg])]
        if titolo_prezzi not in titoli_h2:
            err(18, f"{p}: il titolo dei prezzi dev'essere «{titolo_prezzi}» (<h2>)")
        prima, link, dopo = A["scrivici"][lg]
        attesi += [A["scrivici_titolo"][lg], normalizza(prima) + f" [[a {A['scrivici_href']}]] " + link + dopo]
        if A["scrivici_titolo"][lg] not in titoli_h2:
            err(18, f"{p}: il titolo «{A['scrivici_titolo'][lg]}» non è un <h2>")
        if f'href="{A["scrivici_href"]}"' not in (RADICE / p).read_text(encoding="utf-8"):
            err(18, f"{p}: manca il collegamento {A['scrivici_href']}")
        pos = 0
        for x in attesi:
            k = seq.find(x, pos)
            if k < 0:
                err(18, f"{p}: manca, o non è al suo posto, «{x[:60]}»")
            else:
                pos = k + len(x)
        for x in assenti:
            if x in seq:
                err(18, f"{p}: c'è «{x[:60]}», che deve uscire (frase non vera)")

    # 19. pagine legali nella veste nuova, sitemap.xml e robots.txt (lavoro 13, §7, §8.1, §10)
    lunghe = ["informativa/index.html", "termini/index.html", "en/informativa/index.html", "en/terms/index.html"]
    for p in PAGINE_LEGALI:
        if p not in analisi:
            continue
        lg = 1 if p.startswith("en/") else 0
        t = (RADICE / p).read_text(encoding="utf-8")
        e = analisi[p]
        c = re.search(r'<footer class="piede">(.*?)</footer>', t, re.S)
        if not c:
            err(19, f"{p}: manca il piè di pagina")
            continue
        piede = c.group(1)
        nav_piede = re.search(r'<nav aria-label="[^"]+"><ul>(.*?)</ul></nav>', piede, re.S)
        voci = re.findall(r'<li><a href="([^"]+)"[^>]*>([^<]+)</a></li>', nav_piede.group(1)) if nav_piede else []
        attese = [(h, html.escape(x, quote=True)) for h, x in testi.PIEDE["voci"][lg]]
        if voci != attese:
            err(19, f"{p}: voci del piè di pagina {[h for h, _ in voci]}, attese {[h for h, _ in attese]}")
        prima, link, href, dopo = testi.PIEDE["editore"][lg]
        riga = (f'<p class="editore">{html.escape(prima, quote=True)}<a href="{href}">{html.escape(link, quote=True)}</a>'
                f'{html.escape(dopo, quote=True)}</p>')
        if riga not in piede:
            err(19, f"{p}: nel piè di pagina manca la riga dell'editore (§4.1)")
        luogo, posta, pec = testi.PIEDE["indirizzo"][lg]
        riga = (f'<p class="indirizzo">{html.escape(luogo, quote=True)} · <a href="mailto:{posta}">{posta}</a> · '
                f'{html.escape(pec, quote=True)}</p>')
        if riga not in piede:
            err(19, f"{p}: nel piè di pagina manca la riga dell'indirizzo (§4.1)")
        if e.primo_link != "#contenuto" or '<header class="testata">' not in t:
            err(19, f"{p}: testata nuova mancante")
        if f'class="marchio" href="{"/en/" if lg else "/"}"' not in t and f'href="{"/en/" if lg else "/"}" class="marchio"' not in t:
            err(19, f"{p}: nella testata manca il marchio piccolo che porta alla home")
        if f'href="{url_di(p)}" aria-current="page"' not in piede:
            err(19, f"{p}: nel piè di pagina la voce della pagina non è segnata aria-current=page")
        for m in re.finditer(r'<div class="tabella-pubblica"([^>]*)>', t):
            if 'role="region"' not in m.group(1) or 'tabindex="0"' not in m.group(1) or "aria-label=" not in m.group(1):
                err(19, f"{p}: tabella che scorre di lato senza role=region, tabindex=0 e aria-label")
        if p in lunghe:
            ind = re.search(r'<nav class="indice indice-generato" aria-label="([^"]+)">(.*?)</nav>', t, re.S)
            h2 = re.findall(r'<h2 id="([^"]+)">', t)
            if not ind:
                err(19, f"{p}: pagina lunga senza indice (nav.indice-generato)")
            else:
                if ind.group(1) != ("On this page" if lg else "In questa pagina"):
                    err(19, f"{p}: etichetta dell'indice «{ind.group(1)}»")
                href_i = re.findall(r'<a href="#([^"]+)">', ind.group(2))
                if href_i != h2:
                    err(19, f"{p}: l'indice ha {len(href_i)} voci, i titoli <h2> con id sono {len(h2)}, o sono in altro ordine")
                if t.find('class="indice indice-generato"') > t.find("<h2"):
                    err(19, f"{p}: l'indice dev'essere prima del primo <h2>")
    # sitemap.xml: ogni pagina senza noindex, una volta sola, con le sorelle (xhtml:link); nessuna pagina con noindex
    sm = RADICE / "sitemap.xml"
    if not sm.exists():
        err(19, "manca sitemap.xml")
    else:
        import xml.etree.ElementTree as ET
        radice = None
        try:
            radice = ET.fromstring(sm.read_bytes())
        except ET.ParseError as x:
            err(19, f"sitemap.xml non è XML valido: {x}")
        if radice is not None:
            ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9", "x": "http://www.w3.org/1999/xhtml"}
            if radice.tag != "{http://www.sitemaps.org/schemas/sitemap/0.9}urlset":
                err(19, f"sitemap.xml: radice {radice.tag}")
            locs = [u.findtext("s:loc", namespaces=ns) for u in radice.findall("s:url", ns)]
            attese_loc = sorted("https://nerina.eu" + url_di(p) for p in pubblicate if not analisi[p].noindex)
            if sorted(locs) != attese_loc:
                err(19, f"sitemap.xml: indirizzi {sorted(locs)}, attesi {attese_loc} (solo le pagine senza noindex)")
            if len(set(locs)) != len(locs):
                err(19, "sitemap.xml: indirizzi ripetuti")
            for u in radice.findall("s:url", ns):
                loc = u.findtext("s:loc", namespaces=ns) or ""
                alt = {a.get("hreflang"): a.get("href") for a in u.findall("x:link", ns)}
                pag = loc.removeprefix("https://nerina.eu").lstrip("/") + "index.html"
                if pag in SORELLA and pag in analisi:
                    it_ = pag if not pag.startswith("en/") else SORELLA[pag]
                    en_ = SORELLA[it_]
                    voluto = {"it": "https://nerina.eu" + url_di(it_), "en": "https://nerina.eu" + url_di(en_),
                              "x-default": "https://nerina.eu" + url_di(it_)}
                    if alt != voluto:
                        err(19, f"sitemap.xml: {loc} ha le alternative {alt}, volute {voluto}")
    rb = RADICE / "robots.txt"
    if not rb.exists():
        err(19, "manca robots.txt")
    else:
        righe = [r.strip() for r in rb.read_text(encoding="utf-8").splitlines() if r.strip()]
        if righe != ["User-agent: *", "Allow: /", "Sitemap: https://nerina.eu/sitemap.xml"]:
            err(19, f"robots.txt: {righe}")
    # sito.css: pagina lunga con interlinea larga; le tabelle scorrono di lato
    if css_sito.exists():
        css = css_sito.read_text(encoding="utf-8")
        m = re.search(r"\.pagina-testo\s*\{[^}]*line-height:\s*([\d.]+)", css)
        if not m or float(m.group(1)) < 1.7:
            err(19, "sito.css: .pagina-testo senza line-height >= 1,7 (interlinea larga della pagina lunga)")
        if not re.search(r"\.tabella-pubblica\s*\{[^}]*overflow-x:\s*auto", css):
            err(19, "sito.css: .tabella-pubblica senza overflow-x: auto")
        if ".indice-generato" not in css:
            err(19, "sito.css: nessuna regola per .indice-generato")

    # 20. identità v1 (D-IO)
    for modo, voluti in GETTONI_KIT.items():
        if gettoni.RECANATI[modo] != voluti:
            diversi = sorted(k for k in set(voluti) | set(gettoni.RECANATI[modo])
                             if gettoni.RECANATI[modo].get(k) != voluti.get(k))
            err(20, f"gettoni Recanati {modo} diversi dal kit: {diversi}")
    if css_sito.exists():
        css = re.sub(r"/\*.*?\*/", "", css_sito.read_text(encoding="utf-8"), flags=re.S)
        senza_gettoni = re.sub(r"(?<=[{;\s])--[a-z0-9-]+\s*:\s*#[0-9a-fA-F]{6}\s*;", "", css)
        a_mano = re.findall(r"#[0-9a-fA-F]{3,8}\b|\b(?:rgba?|hsla?|oklab|oklch)\(|:\s*(?:white|black)\b", senza_gettoni)
        if a_mano:
            err(20, f"sito.css: colori scritti a mano fuori dai gettoni {a_mano}")
        definite = set(re.findall(r"(--[a-z0-9-]+)\s*:", css))
        mancanti = sorted(set(re.findall(r"var\((--[a-z0-9-]+)\)", css)) - definite)
        if mancanti:
            err(20, f"sito.css: variabili usate e non definite {mancanti}")
        a = re.search(r"(?m)^a\s*\{([^}]*)\}", css)
        for regola in ("color: var(--inchiostro);", "text-decoration: underline;", "text-decoration-thickness: 1px;",
                       "text-underline-offset: 4px;"):
            if not a or regola not in a.group(1):
                err(20, f"sito.css: collegamento non come il kit, manca «{regola}»")
        if re.search(r"font-style\s*:\s*(italic|oblique)", css):
            err(20, "sito.css: niente corsivo")
    vecchio = re.compile(r"marchio-(?:chiaro|scuro)(?:-\d+)?\.(?:webp|png|svg)|/immagini/marchio-(?:chiaro|scuro)-")
    strumenti = [x for x in (RADICE / "strumenti").glob("*.py") if x.name != "controlla.py"]
    for f_ in [RADICE / p for p in pagine] + [RADICE / "sito.css"] + strumenti:
        if f_.exists() and vecchio.search(f_.read_text(encoding="utf-8")):
            err(20, f"{f_.relative_to(RADICE).as_posix()}: usa ancora il marchio vecchio")
    for f_ in (RADICE / "immagini").glob("*marchio*"):
        if not f_.name.startswith("marchio-v1-"):
            err(20, f"file del marchio vecchio ancora nel sito: immagini/{f_.name}")
    misure_marchio = {}
    for modo in ("chiaro", "scuro"):
        for larg in MARCHIO_LARGHEZZE:
            rel = f"immagini/marchio-v1-{modo}-{larg}.webp"
            f_ = RADICE / rel
            dim = dimensioni_webp(f_.read_bytes()) if f_.exists() else None
            if not dim or dim[0] != larg:
                err(20, f"{rel}: manca o non è un WebP largo {larg} ({dim})")
            else:
                misure_marchio["/" + rel] = dim
                stampa_info.append(f"marchio {rel}: {dim[0]}×{dim[1]}, {f_.stat().st_size / 1024:.1f} KB")
    for p in pubblicate:
        e = analisi[p]
        marchi = [i for i in e.immagini if "/immagini/marchio-v1-" in i.get("src", "")]
        if len(marchi) != (0 if p in HOME + ATTESA + VETRINA else 1):
            err(20, f"{p}: {len(marchi)} marchi nuovi, atteso {0 if p in HOME + ATTESA + VETRINA else 1}")
        for i in marchi:
            dim = misure_marchio.get(i["src"])
            if dim and abs(int(i["height"]) - int(i["width"]) * dim[1] / dim[0]) > 1:
                err(20, f"{p}: marchio deformato ({i['width']}×{i['height']} contro {dim[0]}×{dim[1]})")
        if e.icone != ["/favicon-32.png"]:
            err(20, f"{p}: favicon {e.icone}, attesa /favicon-32.png")
    pc = RADICE / "passero.css"
    if not pc.exists():
        err(20, "manca passero.css")
    else:
        resto = re.sub(r"/\*.*?\*/", "", pc.read_text(encoding="utf-8"), flags=re.S)
        resto = re.sub(r"--p-[a-z0-9-]+:(?:#[0-9a-f]{6}|rgba\(\d+,\d+,\d+,[\d.]+\));", "", resto)
        if re.sub(r"\s", "", resto) != ".passero{}@media(prefers-color-scheme:dark){.passero{}}":
            err(20, f"passero.css: c'è altro oltre alle variabili --p-… del passero: {resto.strip()[:80]!r}")
    fav = RADICE / "favicon-32.png"
    dati = fav.read_bytes() if fav.exists() else b""
    if dati[:8] != b"\x89PNG\r\n\x1a\n" or (int.from_bytes(dati[16:20], "big"), int.from_bytes(dati[20:24], "big")) != (32, 32):
        err(20, "favicon-32.png manca o non è un PNG 32×32")

    # 21. «Iscriviti» (lavoro 01 del 5/12)
    for p in ATTESA:
        if p not in analisi:
            err(21, f"manca la pagina {p}")
            continue
        lg = 1 if p.startswith("en/") else 0
        e = analisi[p]
        grezzo = (RADICE / p).read_text(encoding="utf-8")
        seq, moduli = sequenza(grezzo)
        if not vera(("A8",)):
            err(21, f"{p}: A8 non è `vera`: la pagina afferma che serve un invito")
        if normalizza(e.titolo) != normalizza(testi.ATTESA["titolo"][lg]):
            err(21, f"{p}: <title> «{e.titolo}»")
        if [tx for lv, tx in e.titoli if lv == 1] != [H["attesa_titolo"][lg]]:
            err(21, f"{p}: <h1> diverso da «{H['attesa_titolo'][lg]}»")
        if moduli:
            err(21, f"{p}: {moduli} elementi di modulo")
        voluto = " ".join([H["attesa_titolo"][lg], f"[[img {ILLUSTRAZIONE}]]", normalizza(H["attesa_testo"][lg]),
                           f"[[a {H['attesa_href'][lg]}]]",
                           normalizza(H["attesa_link"][lg]), normalizza(H["attesa_nota"][lg])])
        if seq != voluto:
            err(21, f"{p}: in <main> «{seq[:120]}…», atteso «{voluto[:120]}…»")
        if f'<a class="pulsante pulsante-pieno" href="{H["attesa_href"][lg]}">' not in grezzo:
            err(21, f"{p}: il mailto non è un pulsante")
        oggetto = re.search(r"subject=([^&]+)", H["attesa_href"][lg])
        from urllib.parse import unquote
        if not oggetto or unquote(oggetto.group(1)) not in H["attesa_testo"][lg]:
            err(21, f"{p}: l'oggetto del mailto non è quello scritto nel testo")
        alt = ("Una panchina con una lanterna accesa", "A bench with a lit lantern")[lg]
        if (f'<img class="illustrazione" src="{ILLUSTRAZIONE}" width="240" height="240" alt="{alt}" '
                'decoding="async">') not in grezzo:
            err(21, f"{p}: manca l'illustrazione, o non ha misure e alt giusti")
        if "posto-illustrazione" in grezzo:
            err(21, f"{p}: c'è ancora il segnaposto")
        scritta = (RADICE / "strumenti" / "scritta.svg").read_text(encoding="utf-8").strip()
        casa, nome = ("/en/", "Nerina, home page") if lg else ("/", "Nerina, pagina iniziale")
        testata = re.search(r'<header class="testata">(.*?)</header>', grezzo, re.S)
        if not testata or f'<a class="scritta" href="{casa}" aria-label="{nome}">{scritta}</a>' not in testata.group(1):
            err(21, f"{p}: nella testata manca la scritta della home")
        if e.noindex:
            err(21, f"{p}: ha il noindex")

    f_ill = RADICE / ILLUSTRAZIONE.lstrip("/")
    if not f_ill.exists():
        err(21, f"manca {ILLUSTRAZIONE}")
    else:
        s = f_ill.read_text(encoding="utf-8")
        if not s.startswith('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240"'):
            err(21, f"{ILLUSTRAZIONE}: non è l'SVG 240 × 240 di Design")
        for vietato in ("<metadata", "c2pa", "<script", "<image", "<foreignObject", "<text", "@import"):
            if vietato in s:
                err(21, f"{ILLUSTRAZIONE}: c'è «{vietato}»")
        if re.search(r'(?:href|src)="(?!#)', s) or re.search(r"url\((?!#)", s):
            err(21, f"{ILLUSTRAZIONE}: riferimento a un altro file")
        stampa_info.append(f"illustrazione {ILLUSTRAZIONE}: {len(s.encode()) / 1024:.1f} KB, "
                           f"{len(gzip.compress(s.encode(), 9)) / 1024:.1f} KB con gzip")

    # 22. il passero (lavoro 01 del 5/12)
    giusto = passero.html()
    for p in HOME:
        if p in analisi and giusto not in (RADICE / p).read_text(encoding="utf-8"):
            err(22, f"{p}: il passero non è quello di strumenti/passero.svg con la posa ferma dell'attesa")
    pj = RADICE / "passero.js"
    if pj.exists():
        testo_js = pj.read_text(encoding="utf-8")
        if testo_js != passero.js():
            err(22, "passero.js diverso da strumenti/passero-motore.js + moto-attesa.json (rifare costruisci.py)")
        if 'matchMedia("(prefers-reduced-motion: reduce)")' not in testo_js:
            err(22, "passero.js non ascolta prefers-reduced-motion")
        lista = re.search(r'\[("volo".*?)\]\.forEach', testo_js, re.S)
        for nome in re.findall(r'"([a-z0-9-]+)"', lista.group(1) if lista else ""):
            if f'<g id="p-{nome}"' not in giusto:
                err(22, f"passero.js muove p-{nome}, che nel passero non c'è")
        if not lista:
            err(22, "passero.js: manca l'elenco dei gruppi")
    if pc.exists() and pc.read_text(encoding="utf-8") != passero.css():
        err(22, "passero.css diverso da strumenti/passero-colori.json (rifare costruisci.py)")

    # 23-27. le cinque pagine nuove (D-VT)
    controlla_vetrina(err, analisi, stampa_info, righe_contrasto)

    print("Pagine controllate:", len(pagine))
    print("Contrasti:")
    for r in righe_contrasto:
        print("  ", r)
    for r in stampa_info:
        print(r)
    falliti = sorted({n for n, _ in err.voci})
    if err.voci:
        print(f"\n{len(err.voci)} errori; controlli falliti: {', '.join(map(str, falliti))}")
        for n, m in err.voci:
            print(" -", m)
        print("\nRIEPILOGO " + " ".join(f"{n}:{'R' if n in falliti else 'V'}" for n in range(1, 28)))
        return 1
    print("\nTutti i controlli 1-27 superati.")
    print("RIEPILOGO " + " ".join(f"{n}:V" for n in range(1, 28)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
