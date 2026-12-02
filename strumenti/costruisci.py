"""Costruisce le pagine di nerina.eu («sito semplice», 1/12/2026).

Le 10 pagine legali partono da sorgenti/legali/ (esportate dal prototipo: vedi sorgenti/LEGGIMI.md):
- tiene <head> (lang, hreflang, noindex, titolo) e il contenuto di <main>;
- controlla le frasi col nome (blocco NOME, decisione 17/11, passo 4) e cambia l'impaginazione;
- rifà testata, piè di pagina e 404.
Ritorno e pulizia (lavoro 08): via home v6, pagine delle funzioni, temi, JavaScript, Literata e Atkinson. La home e
«Per le aziende» (it, en) non ci sono ancora: le scrivono i lavori 11 e 12; il lavoro 13 rifà testata e piè di pagina
nella veste nuova.
Uso: uv run --no-project python -X utf8 strumenti/costruisci.py   (dalla radice del repository)
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import grafica as g  # noqa: E402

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
    return (f'<a class="salta" href="#contenuto">{c["salta"]}</a>\n'
            f'<header class="testata"><div class="testata-in">\n'
            f'{g.marchio(c["casa"], c["marchio"])}\n{selettore(lang, url_it, url_en)}\n</div></header>')


def piede(lang, voci, url_it, url_en, attuale):
    c = CHROME[lang]
    li = "".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == attuale else ""}>{t}</a></li>' for h, t in voci)
    return (f'<footer class="piede"><div class="piede-in">\n'
            f'<nav aria-label="{c["pagine"]}"><ul>{li}</ul></nav>\n{selettore(lang, url_it, url_en, "lingua lingua-piede")}\n</div></footer>')


# Nessun JavaScript, nessun carattere da fuori: solo il foglio di stile del sito. [I] Il collegamento a
# /fonti/fonti-v13.css lo aggiunge il lavoro che scrive i caratteri (10) e la veste (11, 13).
RISORSE = '<link rel="stylesheet" href="/sito.css">\n'


def documento(lang, testa, classe, corpo_html, url_it, url_en, voci, attuale):
    colori = ('<meta name="theme-color" content="#f8f1e6" media="(prefers-color-scheme: light)">\n'
              '<meta name="theme-color" content="#1a120d" media="(prefers-color-scheme: dark)">\n')
    # via i fogli di stile dei caratteri e dei temi della v6 (fonti-v12.css, temi.css): restano solo quelli del sito
    testa = re.sub(r'<link rel="stylesheet" href="/(?:fonti|temi)[^"]*">\n', "", testa)
    testa = testa.replace('<link rel="stylesheet" href="/sito.css">\n', RISORSE)
    return (f'<!doctype html>\n<html lang="{lang}">\n<head>\n{testa}{colori}</head>\n<body class="{classe}">\n'
            f"{testata(lang, url_it, url_en)}\n<main id=\"contenuto\">\n{corpo_html.strip()}\n</main>\n"
            f"{piede(lang, voci, url_it, url_en, attuale)}\n</body>\n</html>\n")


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
    voci = [("/", "Pagina iniziale"), ("/contatti/", "Contatti"), ("/informativa/", "Informativa"),
            ("/termini/", "Termini"), ("/sicurezza-minori/", "Sicurezza dei minori"),
            ("/elimina-account/", "Elimina l&#x27;account")]
    return documento("it", testa, "pagina-404", corpo, "/", "/en/", voci, None)


def main():
    # Solo le 10 pagine legali e la 404. Home e «Per le aziende» arrivano con i lavori 11 e 12.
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
    (RADICE / "404.html").write_text(pagina_404(), encoding="utf-8")
    (RADICE / ".nojekyll").write_text("", encoding="utf-8")
    print("scritte 404.html e .nojekyll")


if __name__ == "__main__":
    main()
