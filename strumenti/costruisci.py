"""Costruisce le pagine di nerina.eu con la grafica v1 (18/11/2026).

Le 10 pagine legali partono da sorgenti/legali/ (esportate dal prototipo: vedi sorgenti/LEGGIMI.md):
- tiene <head> (lang, hreflang, noindex, titolo) e il contenuto di <main>;
- controlla le frasi col nome (blocco NOME, decisione 17/11, passo 4) e cambia l'impaginazione;
- rifà testata, piè di pagina, pagina iniziale e 404.
Uso: python3 strumenti/costruisci.py   (dalla radice del repository)
"""
import html
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import grafica as g  # noqa: E402
import casa as casa_v2  # noqa: E402
import funzioni as fz  # noqa: E402
import temi  # noqa: E402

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
               tabella="Tabella: scorre di lato", indice="In questa pagina", sezioni="Sezioni",
               voci=[("come-funziona", "Come funziona"), ("passero", "Il passero"), ("privacy", "Privacy"),
                     ("domande", "Domande")],
               titolo="Nerina · Trova chi parla la tua lingua",
               descrizione="Nerina è il social senza feed e senza post: racconti in privato al passero, "
                           "un&#x27;intelligenza artificiale, che cosa cerchi, e lui ti porta proposte pensate per te. "
                           "Privacy dal primo giorno. Pilota su invito."),
    "en": dict(salta="Skip to content", casa="/en/", marchio="Nerina, home page", pagine="Site pages",
               tabella="Table: scrolls sideways", indice="On this page", sezioni="Sections",
               voci=[("come-funziona", "How it works"), ("passero", "The sparrow"), ("privacy", "Privacy"),
                     ("domande", "FAQ")],
               titolo="Nerina · Find people who speak your language",
               descrizione="Nerina is the social app with no feed and no posts: tell the sparrow, an AI, in private "
                           "what you are looking for, and it brings you proposals made for you. Privacy from day one. "
                           "Invite-only pilot."),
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
    """Selettore della lingua: due voci con bandiera, quella attuale segnata."""
    voci = []
    for codice, url, nome, bandiera in (("it", url_it, "Italiano", g.bandiera("it")),
                                        ("en", url_en, "English", g.bandiera("en"))):
        attuale = codice == lang
        voci.append(f'<a href="{url}" hreflang="{codice}" lang="{codice}" aria-label="{nome}"'
                    f'{" aria-current=\"true\"" if attuale else ""}>{bandiera}<span>{codice.upper()}</span></a>')
    return f'<nav class="{classe}" aria-label="Lingua · Language">{"".join(voci)}</nav>'


def testata(lang, url_it, url_en):
    c = CHROME[lang]
    e = fz.ETICHETTE[lang]
    return (f'<a class="salta" href="#contenuto">{c["salta"]}</a>\n'
            f'<header class="testata"><div class="testata-in">\n'
            f'<a class="testata-funzioni" href="{e["indice"]}">{e["funzioni"]}</a>\n'
            f'{g.marchio(c["casa"], c["marchio"])}\n{selettore(lang, url_it, url_en)}\n</div></header>')


def piede(lang, voci, url_it, url_en, attuale):
    c = CHROME[lang]
    e = fz.ETICHETTE[lang]
    voci = [(e["indice"], e["funzioni"])] + list(voci)
    li = "".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == attuale else ""}>{t}</a></li>' for h, t in voci)
    return (f'<footer class="piede"><div class="piede-in">\n<div class="piede-marchio">{g.logo(classe="logo logo-piede", piccolo=True)}</div>\n'
            f'<nav aria-label="{c["pagine"]}"><ul>{li}</ul></nav>\n{selettore(lang, url_it, url_en, "lingua lingua-piede")}\n</div></footer>')


RISORSE = ('<link rel="stylesheet" href="/temi.css">\n<link rel="stylesheet" href="/sito.css">\n'
           '<script src="/sito.js"></script>\n')


def documento(lang, testa, classe, corpo_html, url_it, url_en, voci, attuale):
    colori = ('<meta name="theme-color" content="#f8f1e6" media="(prefers-color-scheme: light)">\n'
              '<meta name="theme-color" content="#1a120d" media="(prefers-color-scheme: dark)">\n')
    testa = testa.replace('<link rel="stylesheet" href="/sito.css">\n', RISORSE)
    return (f'<!doctype html>\n<html lang="{lang}">\n<head>\n{testa}{colori}</head>\n<body class="{classe}">\n'
            f"{testata(lang, url_it, url_en)}\n<main id=\"contenuto\">\n{corpo_html.strip()}\n</main>\n"
            f"{piede(lang, voci, url_it, url_en, attuale)}\n</body>\n</html>\n")


def testa_nuova(lang, titolo, descrizione, url_it, url_en):
    return (f'<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<meta name="color-scheme" content="light dark">\n<title>{titolo}</title>\n'
            f'<meta name="description" content="{descrizione}">\n'
            f'<link rel="alternate" hreflang="it" href="https://nerina.eu{url_it}">\n'
            f'<link rel="alternate" hreflang="en" href="https://nerina.eu{url_en}">\n'
            f'<link rel="alternate" hreflang="x-default" href="https://nerina.eu{url_it}">\n'
            f'<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
            f'<link rel="stylesheet" href="/fonti/fonti-v12.css">\n<link rel="stylesheet" href="/sito.css">\n')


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
    corpo = corpo.replace('<div class="tabella-pubblica">',
                          f'<div class="tabella-pubblica" role="region" tabindex="0" aria-label="{c["tabella"]}">')
    corpo = corpo.replace('<p class="bozza-pagina" role="note">',
                          f'<p class="bozza-pagina" role="note">{g.icona("bozza")}<span>') \
        if 'class="bozza-pagina"' in corpo else corpo
    corpo = re.sub(r'(<p class="bozza-pagina" role="note">.*?)</p>', r"\1</span></p>", corpo, count=1, flags=re.S)
    return corpo


def pagina_404():
    testa = ('<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
             '<meta name="color-scheme" content="light dark">\n<title>Pagina non trovata · Page not found · Nerina</title>\n'
             '<meta name="robots" content="noindex">\n<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
             '<link rel="stylesheet" href="/fonti/fonti-v12.css">\n<link rel="stylesheet" href="/sito.css">\n')
    corpo = (f'<p class="logo-404">{g.logo(classe="logo logo-grande")}</p>\n'
             '<section>\n<h1>Pagina non trovata</h1>\n<p>Questo indirizzo non esiste su nerina.eu. '
             'Forse è cambiato o c&#x27;è un errore di battitura.</p>\n'
             '<p><a href="/">Torna a «Che cos&#x27;è Nerina»</a> · <a href="/contatti/">Contatti</a></p>\n</section>\n'
             '<section lang="en">\n<h2>Page not found</h2>\n<p>This address does not exist on nerina.eu. '
             'It may have changed, or there may be a typo.</p>\n'
             '<p><a href="/en/">Go to «What is Nerina»</a> · <a href="/en/contact/">Contact</a></p>\n</section>')
    voci = [("/", "Che cos&#x27;è Nerina"), ("/contatti/", "Contatti"), ("/informativa/", "Informativa"),
            ("/termini/", "Termini"), ("/sicurezza-minori/", "Sicurezza dei minori"),
            ("/elimina-account/", "Elimina l&#x27;account")]
    return documento("it", testa, "pagina-404", corpo, "/", "/en/", voci, None)


def main():
    (RADICE / "temi.css").write_text(temi.css(), encoding="utf-8")
    voci_casa = {}
    # La pagina iniziale di ogni lingua prima delle sue pagine legali: l'ordine fissa gli id dei disegni (bandiere).
    for p in ["index.html", *PAGINE[:5], "en/index.html", *PAGINE[5:]]:
        attuale = "/" + p.removesuffix("index.html")
        if p in ("index.html", "en/index.html"):
            # non è una pagina legale e non ha un sorgente: testa e corpo dai generatori; le voci del piè sono quelle
            # esportate, le stesse in tutte le pagine di una lingua
            lang = "en" if p.startswith("en/") else "it"
            voci = voci_casa[lang] = parti(originale("en/contact/index.html" if lang == "en"
                                                     else "contatti/index.html"))[4]
            c = CHROME[lang]
            testa = testa_nuova(lang, c["titolo"], c["descrizione"], "/", "/en/")
            corpo, classe, url_it, url_en = casa_v2.casa(lang), "pagina-casa", "/", "/en/"
        else:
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
    # pagine delle funzioni
    for lang in ("it", "en"):
        e = fz.ETICHETTE[lang]
        pagine = [(e["indice"], fz.indice(lang), e["titolo_indice"], e["attacco_indice"],
                   fz.ETICHETTE["it"]["indice"], fz.ETICHETTE["en"]["indice"])]
        for k in fz.FUNZIONI:
            d = fz.FUNZIONI[k][lang]
            pagine.append((fz.url_funzione(k, lang), fz.pagina(k, lang), f"{d['nome']} · Nerina", d["frase"],
                           fz.url_funzione(k, "it"), fz.url_funzione(k, "en")))
        for url, corpo, titolo, descr, url_it, url_en in pagine:
            dest = RADICE / url.strip("/") / "index.html"
            dest.parent.mkdir(parents=True, exist_ok=True)
            testa = testa_nuova(lang, titolo, re.sub(r"<[^>]+>", "", descr), url_it, url_en)
            dest.write_text(documento(lang, testa, "pagina-funzione", corpo, url_it, url_en, voci_casa[lang], url),
                            encoding="utf-8")
            print("scritta", dest.relative_to(RADICE))
    (RADICE / "404.html").write_text(pagina_404(), encoding="utf-8")
    (RADICE / ".nojekyll").write_text("", encoding="utf-8")
    print("scritte 404.html e .nojekyll")


if __name__ == "__main__":
    main()
