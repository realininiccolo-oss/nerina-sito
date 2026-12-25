"""Costruisce le pagine di nerina.eu («sito semplice», 1/12/2026).

Le 10 pagine legali partono da sorgenti/legali/ (esportate dal prototipo: vedi sorgenti/LEGGIMI.md):
- tiene <head> (lang, hreflang, noindex, titolo) e il contenuto di <main>;
- controlla le frasi col nome (blocco NOME, decisione 17/11, passo 4) e cambia l'impaginazione;
- rifà testata, piè di pagina e 404.
Ritorno e pulizia (lavoro 08): via home v6, pagine delle funzioni, temi, JavaScript, Literata e Atkinson.
Lavoro 11: home it/en (testi in strumenti/testi.py, frasi non vere lasciate fuori secondo affermazioni.json), sito.css
(gettoni.py + stile.css), testata e piè di pagina nuovi su home e 404. «Per le aziende» (lavoro 12: aziende/, en/business/, noindex, §A.4); il
lavoro 13: le legali nella veste nuova (piè di pagina del §4.1, indice dei titoli, interlinea larga),
sitemap.xml e robots.txt.
Dal 26/12/2026 (D-VT) la pagina iniziale italiana e /per-te/, /mestieri/, /associazioni/, /sicurezza/ vengono da
sorgenti/vetrina/ (strumenti/vetrina.py); pagina_casa() scrive solo quella inglese.
Uso: uv run --no-project python -X utf8 strumenti/costruisci.py   (dalla radice del repository)
"""
import html
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import config  # noqa: E402
import gettoni as g_gettoni  # noqa: E402
import grafica as g  # noqa: E402
import passero  # noqa: E402
import testi  # noqa: E402
import vetrina  # noqa: E402

RADICE = pathlib.Path(__file__).resolve().parent.parent
SORGENTI = RADICE / "sorgenti" / "legali"

# Le pagine legali: stesso percorso in sorgenti/legali/ e nel sito (gli indirizzi sono già dati a Google).
PAGINE = [
    "contatti/index.html", "elimina-account/index.html", "sicurezza-minori/index.html",
    "informativa/index.html", "termini/index.html",
    "en/contact/index.html", "en/delete-account/index.html", "en/child-safety/index.html",
    "en/informativa/index.html", "en/terms/index.html",
]

EDITORE_IT = ("Nerina è pubblicata con il nome <strong>Nerina Devs</strong>. Chi è il titolare del trattamento è "
              "scritto nell&#x27;<a href=\"/informativa/#chi-tratta-i-dati\">informativa</a>.")
# [I] in inglese l'ancora è #who-processes-the-data: #chi-tratta-i-dati non esiste nella pagina inglese.
EDITORE_EN = ("Nerina is published under the name <strong>Nerina Devs</strong>. The data controller is named in the "
              "<a href=\"/en/informativa/#who-processes-the-data\">privacy policy</a>.")



def ferma(frase):
    """Coppia vecchio → nuovo con vecchio == nuovo: non cambia niente, ma la frase deve esserci una volta sola."""
    return frase, frase


# Passo 4 (frasi col nome). Dal 01/12 i testi in sorgenti/legali/ hanno già le frasi senza nome, quindi ogni coppia è
# «ferma»: se una frase cambia o sparisce, la costruzione si ferma con il nome del file e la coppia va aggiornata.
# Se un testo tornasse col nome, si rimette qui la coppia (frase col nome, frase senza). Testo HTML esatto dei sorgenti.
NOME = {
    "contatti/index.html": [
        ferma(EDITORE_IT + " Nel pilota Nerina è gestita da una persona fisica, non da una società, a Erbusco (BS)."),
        ferma("il punto di contatto è il responsabile della sicurezza dei minori, a support@nerina.eu"),
    ],
    "elimina-account/index.html": [ferma(EDITORE_IT)],
    "sicurezza-minori/index.html": [
        ferma(EDITORE_IT),
        ferma("Il punto di contatto per la sicurezza dei minori è il <strong>responsabile della sicurezza dei minori di "
              "Nerina</strong>."),
    ],
    "en/contact/index.html": [
        ferma(EDITORE_EN + " During the pilot Nerina is run by a private individual, not a company, in Erbusco (BS), "
              "Italy."),
        ferma("the point of contact is the child safety officer, at support@nerina.eu"),
    ],
    "en/delete-account/index.html": [ferma(EDITORE_EN)],
    "en/child-safety/index.html": [
        ferma(EDITORE_EN),
        ferma("The child safety point of contact is Nerina&#x27;s <strong>child safety officer</strong>."),
    ],
    # I termini v2 non hanno più il link a #il-diario-e-il-passero: «Informativa» è testo semplice.
    "termini/index.html": [ferma("(vedi l&#x27;Informativa).")],
}

CHROME = {
    "it": dict(salta="Vai al contenuto", casa="/", marchio="Nerina, pagina iniziale", pagine="Pagine del sito",
               tabella="Tabella: scorre di lato", indice="In questa pagina"),
    "en": dict(salta="Skip to content", casa="/en/", marchio="Nerina, home page", pagine="Site pages",
               tabella="Table: scrolls sideways", indice="On this page"),
}


def originale(percorso):
    return (SORGENTI / percorso).read_text(encoding="utf-8")


def parti(testo):
    lang = re.search(r'<html lang="([^"]+)"', testo).group(1)
    testa = re.search(r"<head>\n(.*?)</head>", testo, re.S).group(1)
    nav = re.search(r'<nav aria-label="Language · Lingua">(.*?)</nav>', testo, re.S).group(1)
    corpo = re.search(r"<main>\n?(.*?)</main>", testo, re.S).group(1)
    piede = re.findall(r'<a href="([^"]+)">([^<]+)</a>', re.search(r"<footer>(.*?)</footer>", testo, re.S).group(1))
    return lang, testa, nav, corpo, piede


def selettore(lang, url_it, url_en, classe="lingua"):
    """La lingua (lavoro 01 del 5/12): solo la bandiera dell'altra lingua, nessuna sigla; un tocco porta alla stessa
    pagina nell'altra lingua. Etichetta: il nome della lingua («English» / «Italiano»)."""
    altra, url = ("en", url_en) if lang == "it" else ("it", url_it)
    return (f'<nav class="{classe}" aria-label="Lingua · Language"><a href="{url}" hreflang="{altra}" lang="{altra}" '
            f'aria-label="{testi.LINGUE[altra]}">{g.bandiera(altra)}</a></nav>')


def scritta():
    """La scritta «nerina», senza il passero del marchio: la stessa della home e della testata di «Iscriviti»."""
    return (pathlib.Path(__file__).parent / "scritta.svg").read_text(encoding="utf-8").strip()


def testata(lang, url_it, url_en, casa=False, solo_scritta=False):
    """Marchio piccolo a sinistra e lingua a destra; sulla home solo la lingua (la scritta sta sopra l'illustrazione);
    su «Iscriviti» la scritta al centro, senza il passero del marchio, e la lingua a destra (D-JC)."""
    c = CHROME[lang]
    if casa:
        marchio = ""
    elif solo_scritta:
        marchio = f'<a class="scritta" href="{c["casa"]}" aria-label="{c["marchio"]}">{scritta()}</a>\n'
    else:
        marchio = g.marchio(c["casa"], c["marchio"]) + "\n"
    return (f'<a class="salta" href="#contenuto">{c["salta"]}</a>\n'
            f'<header class="testata"><div class="testata-in">\n'
            f'{marchio}{selettore(lang, url_it, url_en)}\n</div></header>')


# Nessun JavaScript, nessun carattere da fuori: Piazzolla locale (lavoro 10) e il foglio di stile del sito (lavoro 11).
RISORSE = '<link rel="stylesheet" href="/fonti/fonti-v13.css">\n<link rel="stylesheet" href="/sito.css">\n'
# La favicon dell'identità v1 (D-IO). favicon.svg resta solo perché i <head> di sorgenti/legali/ la nominano.
ICONA_VECCHIA = '<link rel="icon" href="/favicon.svg" type="image/svg+xml">'
ICONA = '<link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32">'


def scrivi_css():
    """sito.css = variabili dei gettoni Recanati (strumenti/gettoni.py, misurate dal controllo 6) + strumenti/stile.css."""
    testa = ("/* nerina.eu, sito semplice (lavoro 11, 2/12/2026). File scritto da strumenti/costruisci.py: si cambiano\n"
             "   strumenti/gettoni.py (colori) e strumenti/stile.css (regole), non questo file. */\n")
    corpo = (pathlib.Path(__file__).parent / "stile.css").read_text(encoding="utf-8")
    (RADICE / "sito.css").write_text(testa + g_gettoni.variabili_css() + "\n" + corpo, encoding="utf-8", newline="\n")


def e(testo):
    """Testo semplice → HTML (le virgolette semplici come &#x27;, come nei sorgenti legali)."""
    return html.escape(testo, quote=True)


def piede_corto(lang, attuale):
    """Piè di pagina di home e «Iscriviti» (lavoro 01 del 5/12): una riga sola con tre pagine legali."""
    c = CHROME[lang]
    li = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == attuale else ""}>{e(t)}</a></li>'
                 for h, t in testi.PIEDE_CORTO[0 if lang == "it" else 1])
    return f'<footer class="piede piede-corto"><nav aria-label="{c["pagine"]}"><ul>{li}</ul></nav></footer>'


def piede_nuovo(lang, url_it, url_en, attuale):
    """Piè di pagina del §4.1-4.2: home, 404, «Per le aziende» e (lavoro 13) le dieci pagine legali."""
    k = 0 if lang == "it" else 1
    c = CHROME[lang]
    li = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == attuale else ""}>{e(t)}</a></li>'
                 for h, t in testi.PIEDE["voci"][k])
    prima, collegamento, href, dopo = testi.PIEDE["editore"][k]
    luogo, posta, pec = testi.PIEDE["indirizzo"][k]
    return (f'<footer class="piede"><div class="piede-in">\n'
            f'<nav aria-label="{c["pagine"]}"><ul>{li}</ul></nav>\n'
            f'{selettore(lang, url_it, url_en, "lingua lingua-piede")}\n'
            f'<p class="editore">{e(prima)}<a href="{href}">{e(collegamento)}</a>{e(dopo)}</p>\n'
            f'<p class="indirizzo">{e(luogo)} · <a href="mailto:{posta}">{e(posta)}</a> · {e(pec)}</p>\n'
            f'</div></footer>')


def affermazioni():
    return json.loads((RADICE / "strumenti" / "affermazioni.json").read_text(encoding="utf-8"))


def pagina_casa(lang, aff):
    """Home it o en (lavoro 01 del 5/12, Niccolò): l'illustrazione del passero dal bordo in alto, a tutta larghezza, con
    sopra solo la scritta «nerina»; sotto la riga A1 (se `vera`) e due pulsanti, Accedi (Google Play) e Iscriviti (la
    lista d'attesa). Il passero si muove con /passero.js (livelli piena, semplice, ferma)."""
    k = 0 if lang == "it" else 1
    H = testi.HOME
    vera = lambda sigle: all((aff.get(s) or {}).get("stato") == "vera" for s in sigle)
    url_it, url_en = "/", "/en/"
    descr = " ".join(v[1 + k] for v in testi.DESCRIZIONE_HOME if vera(v[0]))
    testa = ('<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
             '<meta name="color-scheme" content="light dark">\n'
             f'<title>{e(H["titolo"][k])}</title>\n<meta name="description" content="{e(descr)}">\n'
             '<link rel="alternate" hreflang="it" href="https://nerina.eu/">\n'
             '<link rel="alternate" hreflang="en" href="https://nerina.eu/en/">\n'
             '<link rel="alternate" hreflang="x-default" href="https://nerina.eu/">\n'
             '<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n<link rel="stylesheet" href="/sito.css">\n'
             '<link rel="stylesheet" href="/passero.css">\n<script src="/passero.js" defer></script>\n')
    parti = [f'<div class="eroe"><div class="scena" role="img" aria-label="{e(H["alt_scena"][k])}">{passero.html()}</div>'
             f'<h1 class="scritta">{scritta()}<span class="nascosto">{e(H["h1"][k])}</span></h1></div>',
             '<div class="sotto">']
    ap = testi.frase_con_sigla(*H["apertura"])
    if vera(ap[0]):
        parti.append(f'<p class="apertura">{e(ap[1 + k])}</p>')
    play = f"https://play.google.com/store/apps/details?id={config.PLAY_ID}"
    parti.append(f'<p class="azioni"><a class="pulsante" href="{play}">{e(H["accedi"][k])}</a>'
                 f'<a class="pulsante pulsante-pieno" href="{H["iscriviti_href"][k]}">{e(H["iscriviti"][k])}</a></p>'
                 '</div>')
    return documento(lang, testa, "pagina-casa", "\n".join(parti), url_it, url_en, None, url_it if k == 0 else url_en,
                     casa=True)


def pagina_attesa(lang, aff):
    """«Iscriviti» it o en (lavoro 01 del 5/12): la lista d'attesa. Testi del blocco «Lista d'attesa» della home di prima
    (§A.2, nota di @legale del 2/12); il collegamento mailto diventa un pulsante. L'illustrazione è quella di Design,
    «lista-attesa» (identita-v1, illustrazioni A, n. 15; D-JC): uguale nei due temi, cambia il fondo."""
    k = 0 if lang == "it" else 1
    H, T = testi.HOME, testi.ATTESA
    url_it, url_en = T["percorso"]
    if not all((aff.get(s) or {}).get("stato") == "vera" for s in ("A8",)):
        sys.exit("A8 non è vera: la pagina «Iscriviti» afferma che serve un invito")
    testa = ('<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
             '<meta name="color-scheme" content="light dark">\n'
             f'<title>{e(T["titolo"][k])}</title>\n'
             f'<link rel="alternate" hreflang="it" href="https://nerina.eu{url_it}">\n'
             f'<link rel="alternate" hreflang="en" href="https://nerina.eu{url_en}">\n'
             f'<link rel="alternate" hreflang="x-default" href="https://nerina.eu{url_it}">\n'
             '<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n<link rel="stylesheet" href="/sito.css">\n')
    corpo = (f'<h1>{e(H["attesa_titolo"][k])}</h1>\n<img class="illustrazione" '
             'src="/immagini/illustrazioni/lista-attesa.svg" width="240" height="240" '
             f'alt="{e(T["alt_illustrazione"][k])}" decoding="async">\n'
             f'<p>{e(H["attesa_testo"][k])}</p>\n'
             f'<p class="azioni"><a class="pulsante pulsante-pieno" href="{H["attesa_href"][k]}">{e(H["attesa_link"][k])}</a></p>\n'
             f'<p class="nota">{e(H["attesa_nota"][k])}</p>')
    return documento(lang, testa, "pagina-attesa", corpo, url_it, url_en, None, url_it if k == 0 else url_en, corto=True,
                     solo_scritta=True)


def pagina_aziende(lang, aff):
    """«Per le aziende» it o en (§4.3-4.4, §A.4). Una voce con una sigla non `vera` in affermazioni.json esce; se di un
    elenco non resta niente esce anche il suo titolo (§0: non si riscrive). Nessuna tabella, nessun importo."""
    k = 0 if lang == "it" else 1
    A = testi.AZIENDE
    vera = lambda sigle: all((aff.get(s) or {}).get("stato") == "vera" for s in sigle)
    url_it, url_en = "/aziende/", "/en/business/"
    descr = " ".join(v[1 + k] for v in testi.DESCRIZIONE_AZIENDE if vera(v[0]))
    robots = '<meta name="robots" content="noindex">\n' if config.AZIENDE_NOINDEX else ""
    testa = ('<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
             '<meta name="color-scheme" content="light dark">\n'
             f'<title>{e(A["titolo"][k])}</title>\n<meta name="description" content="{e(descr)}">\n{robots}'
             f'<link rel="alternate" hreflang="it" href="https://nerina.eu{url_it}">\n'
             f'<link rel="alternate" hreflang="en" href="https://nerina.eu{url_en}">\n'
             f'<link rel="alternate" hreflang="x-default" href="https://nerina.eu{url_it}">\n'
             '<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n<link rel="stylesheet" href="/sito.css">\n')
    parti = [f"<h1>{e(A['h1'][k])}</h1>"]
    ap = testi.frase_con_sigla(*A["apertura"])
    if vera(ap[0]):
        parti.append(f'<p class="apertura-aziende">{e(ap[1 + k])}</p>')
    for titolo, voci in A["elenchi"]:
        vive = [testi.frase_con_sigla(*s) for s in voci if vera(s)]
        if vive:
            li = "".join(f"<li>{e(v[1 + k])}</li>" for v in vive)
            parti.append(f"<section><h2>{e(titolo[k])}</h2><ul>{li}</ul></section>")
    b9 = testi.frase_con_sigla(*A["prezzi_sigle"])
    parti.append(f'<section><h2>{e(A["prezzi_titolo"][k])} <span class="etichetta">{e(A["prezzi_etichetta"][k])}</span>'
                 f'</h2><p>{e(b9[1 + k])}</p><p>{e(testi.PREZZO_PERSONALIZZATO[k])}</p></section>')
    prima, collegamento, dopo = A["scrivici"][k]
    parti.append(f'<section><h2>{e(A["scrivici_titolo"][k])}</h2><p>{e(prima)}'
                 f'<a href="{A["scrivici_href"]}">{e(collegamento)}</a>{e(dopo)}</p></section>')
    return documento(lang, testa, "pagina-testo pagina-aziende", "\n".join(parti), url_it, url_en, None,
                     url_it if k == 0 else url_en)


def documento(lang, testa, classe, corpo_html, url_it, url_en, voci, attuale, casa=False, corto=False,
              solo_scritta=False):
    """`voci` non si usa più (lavoro 13). Piè di pagina: corto (una riga) su home e «Iscriviti» (lavoro 01 del 5/12),
    quello del §4.1-4.2 sulle altre pagine."""
    colori = (f'<meta name="theme-color" content="{g_gettoni.RECANATI["chiaro"]["carta"]}" '
              'media="(prefers-color-scheme: light)">\n'
              f'<meta name="theme-color" content="{g_gettoni.RECANATI["scuro"]["carta"]}" '
              'media="(prefers-color-scheme: dark)">\n')
    # via i fogli di stile dei caratteri e dei temi della v6 (fonti-v12.css, temi.css): restano solo quelli del sito
    testa = re.sub(r'<link rel="stylesheet" href="/(?:fonti|temi)[^"]*">\n', "", testa)
    testa = testa.replace('<link rel="stylesheet" href="/sito.css">\n', RISORSE)
    testa = testa.replace(ICONA_VECCHIA, ICONA)
    fondo = piede_corto(lang, attuale) if (casa or corto) else piede_nuovo(lang, url_it, url_en, attuale)
    return (f'<!doctype html>\n<html lang="{lang}">\n<head>\n{testa}{colori}</head>\n<body class="{classe}">\n'
            f"{testata(lang, url_it, url_en, casa, solo_scritta)}\n<main id=\"contenuto\">\n{corpo_html.strip()}\n</main>\n"
            f"{fondo}\n</body>\n</html>\n")


def impagina(corpo, lang):
    c = CHROME[lang]
    # indice «In questa pagina:» / «On this page:» + elenco di link
    corpo, n = re.subn(
        r"<p>(In questa pagina:|On this page:)</p>\n?(<(ul|ol)>.*?</\3>)",
        lambda m: f'<nav class="indice" aria-label="{c["indice"]}"><p class="indice-titolo">{m.group(1)}</p>'
                  f"{m.group(2)}</nav>", corpo, count=1, flags=re.S)
    if not n:
        # elenco fatto solo di ancore nella stessa pagina (sicurezza dei minori)
        corpo = re.sub(r"<ul>((?:<li><a href=\"#[^\"]+\">[^<]+</a></li>)+)</ul>",
                       lambda m: f'<nav class="indice" aria-label="{c["indice"]}"><ul>{m.group(1)}</ul></nav>',
                       corpo, count=1)
    if 'class="indice"' not in corpo:
        titoli = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', corpo, re.S)
        if len(titoli) >= 8:   # pagina lunga (informativa, termini): indice dei titoli, prima del primo <h2>
            voci = "".join(f'<li><a href="#{i}">{tx}</a></li>' for i, tx in titoli)
            indice = (f'<nav class="indice indice-generato" aria-label="{c["indice"]}">'
                      f'<p class="indice-titolo">{c["indice"]}</p><ol>{voci}</ol></nav>\n')
            k = corpo.index("<h2 ")
            corpo = corpo[:k] + indice + corpo[k:]
    corpo = corpo.replace('<div class="tabella-pubblica">',
                          f'<div class="tabella-pubblica" role="region" tabindex="0" aria-label="{c["tabella"]}">')
    return corpo


def pagina_404():
    testa = ('<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
             '<meta name="color-scheme" content="light dark">\n<title>Pagina non trovata · Page not found · Nerina</title>\n'
             '<meta name="robots" content="noindex">\n<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
             '<link rel="stylesheet" href="/sito.css">\n')
    corpo = ('<section>\n<h1>Pagina non trovata</h1>\n<p>Questo indirizzo non esiste su nerina.eu. '
             'Forse è cambiato o c&#x27;è un errore di battitura.</p>\n'
             '<p><a href="/">Torna alla pagina iniziale</a> · <a href="/contatti/">Contatti</a></p>\n</section>\n'
             '<section lang="en">\n<h2>Page not found</h2>\n<p>This address does not exist on nerina.eu. '
             'It may have changed, or there may be a typo.</p>\n'
             '<p><a href="/en/">Go to the home page</a> · <a href="/en/contact/">Contact</a></p>\n</section>')
    # Lavoro 11: testata e piè di pagina nuovi (§4.1, §7).
    return documento("it", testa, "pagina-404", corpo, "/", "/en/", None, None)


def scrivi_sitemap_robots():
    """sitemap.xml: ogni pagina senza noindex, con la sorella (hreflang); robots.txt (§7). Una pagina è fuori se il suo
    file ha <meta name="robots" content="noindex">: si legge dai file già scritti."""
    coppie = [("/", "/en/"), testi.ATTESA["percorso"], ("/informativa/", "/en/informativa/"), ("/termini/", "/en/terms/"),
              ("/contatti/", "/en/contact/"), ("/elimina-account/", "/en/delete-account/"),
              ("/sicurezza-minori/", "/en/child-safety/"), ("/aziende/", "/en/business/")]
    righe = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for it, en in coppie:
        for url in (it, en):
            f = RADICE / url.lstrip("/") / "index.html"
            if 'name="robots" content="noindex"' in f.read_text(encoding="utf-8"):
                continue
            righe += ["  <url>", f"    <loc>https://nerina.eu{url}</loc>",
                      f'    <xhtml:link rel="alternate" hreflang="it" href="https://nerina.eu{it}"/>',
                      f'    <xhtml:link rel="alternate" hreflang="en" href="https://nerina.eu{en}"/>',
                      f'    <xhtml:link rel="alternate" hreflang="x-default" href="https://nerina.eu{it}"/>', "  </url>"]
    for url in list(vetrina.INDIRIZZI.values())[1:]:    # le pagine nuove, per ora solo in italiano
        righe += ["  <url>", f"    <loc>https://nerina.eu{url}</loc>", "  </url>"]
    righe.append("</urlset>")
    (RADICE / "sitemap.xml").write_text("\n".join(righe) + "\n", encoding="utf-8", newline="\n")
    (RADICE / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://nerina.eu/sitemap.xml\n",
                                       encoding="utf-8", newline="\n")


def main():
    # Le 10 pagine legali, la home (lavoro 11), la 404 e sito.css. «Per le aziende» arriva con il lavoro 12.
    scrivi_css()
    for p in PAGINE:
        attuale = "/" + p.removesuffix("index.html")
        lang, testa, nav, corpo, voci = parti(originale(p))
        for vecchio, nuovo in NOME.get(p, []):
            n = corpo.count(vecchio)
            if n != 1:
                sys.exit(f"sorgenti/legali/{p}: «{vecchio[:50]}…» trovato {n} volte, atteso 1")
            corpo = corpo.replace(vecchio, nuovo)
        corpo, classe = impagina(corpo, lang), "pagina-testo"
        altro = re.search(r'href="([^"]+)"', nav).group(1)
        url_it, url_en = (attuale, altro) if lang == "it" else (altro, attuale)
        (RADICE / p).write_text(documento(lang, testa, classe, corpo, url_it, url_en, voci, attuale), encoding="utf-8")
        print("scritta", p)
    # la home dopo le legali: così i numeri delle bandiere (id dei clipPath) delle legali non cambiano
    aff = affermazioni()
    g.bandiera("en")   # quella della home italiana di prima: tiene fermi i numeri delle bandiere delle pagine che seguono
    (RADICE / "en").mkdir(exist_ok=True)
    (RADICE / "en" / "index.html").write_text(pagina_casa("en", aff), encoding="utf-8", newline="\n")
    print("scritta en/index.html")
    vetrina.scrivi()
    for lang, url in zip(("it", "en"), testi.ATTESA["percorso"]):
        p = url.lstrip("/") + "index.html"
        (RADICE / p).parent.mkdir(parents=True, exist_ok=True)
        (RADICE / p).write_text(pagina_attesa(lang, aff), encoding="utf-8", newline="\n")
        print("scritta", p)
    passero.scrivi()
    print("scritti passero.css e passero.js")
    for lang, p in (("it", "aziende/index.html"), ("en", "en/business/index.html")):
        (RADICE / p).parent.mkdir(parents=True, exist_ok=True)
        (RADICE / p).write_text(pagina_aziende(lang, aff), encoding="utf-8", newline="\n")
        print("scritta", p)
    (RADICE / "404.html").write_text(pagina_404(), encoding="utf-8")
    (RADICE / ".nojekyll").write_text("", encoding="utf-8")
    scrivi_sitemap_robots()
    print("scritte 404.html, .nojekyll, sitemap.xml e robots.txt")


if __name__ == "__main__":
    main()
