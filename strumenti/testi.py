"""Testi del sito semplice (spec §4 e §A). Le frasi sono copiate parola per parola dalla specifica: non si riscrivono.

Qui c'è per ora solo FRASI_CON_SIGLA (lavoro 08): le frasi che portano una sigla della tabella delle affermazioni (§6).
Il controllo 10 di controlla.py le cerca nel testo visibile delle pagine e, per ogni sigla trovata, pretende che
strumenti/affermazioni.json la dia `vera`. Formato di affermazioni.json (lo scrive il lavoro 09):

    {"A1": {"stato": "vera", "dove": "src/.../file.py:123"}, "B7": {"stato": "non trovata", "dove": ""}, ...}

`stato` è «vera», «falsa» o «non trovata». I lavori che scrivono le pagine (home, aziende) aggiungono sotto gli altri
testi e prendono da qui le frasi con sigla, senza ritoccarle: se una frase cambia, cambia anche qui, una volta sola.
Le virgolette semplici (') valgono anche per quelle tipografiche: il controllo le normalizza.
"""

# §A.4: la frase del prezzo personalizzato (nessuna sigla: non è un'affermazione sul codice). Controllo 11.
PREZZO_PERSONALIZZATO = (
    "Il prezzo sarà calcolato per ogni attività, in base a quanto Nerina può fare per lei. Lo stiamo ancora definendo.",
    "The price will be worked out for each business, based on what Nerina can do for it. We are still working it out.",
)

# (sigle, italiano, inglese). A3a e A3b sono le due varianti della riga «Il passero torna»: ne compare una sola,
# secondo config.SENSALE (True = A3a, False = A3b).
FRASI_CON_SIGLA = [
    (("A1",),
     "Dici al passero che cosa cerchi. Lui va a cercare.",
     "Tell the sparrow what you are looking for. It goes and looks."),
    (("A2",),
     "Nel Diario scrivi che cosa ti serve o che cosa offri: qualcuno con cui suonare, un evento a cui andare, una cosa "
     "da comprare o da cedere.",
     "In your Diary, write what you need or what you can offer: someone to play music with, an event to go to, "
     "something to buy or to pass on."),
    (("A3", "A3a"),
     "Il passero è un'intelligenza artificiale. Cerca per te e torna con delle foglie: proposte di persone, eventi e "
     "cose, che puoi accettare o lasciar cadere. A volte torna senza, e va bene così.",
     "The sparrow is an artificial intelligence. It searches for you and comes back with leaves: suggestions of "
     "people, events and things, which you can accept or let fall. Sometimes it comes back with none, and that is "
     "fine."),
    (("A3", "A3b"),
     "Il passero è un'intelligenza artificiale. Cerca per te e torna con delle foglie: proposte di eventi, "
     "associazioni e cose, che puoi accettare o lasciar cadere. A volte torna senza, e va bene così.",
     "The sparrow is an artificial intelligence. It searches for you and comes back with leaves: suggestions of "
     "events, associations and things, which you can accept or let fall. Sometimes it comes back with none, and that "
     "is fine."),
    (("A4", "A5", "A6"),
     "Ogni persona è verificata con un documento, dai 16 anni. Chi vede ciascun tuo dato lo scegli tu. Nerina non "
     "vende dati e non mostra pubblicità.",
     "Every person is verified with an identity document, from the age of 16. You choose who sees each piece of your "
     "information. Nerina does not sell data and shows no advertising."),
    (("A7",),
     "Nerina è in prova: per ora la usano poche persone.",
     "Nerina is being tested: for now only a few people use it."),
    # §A.2: la frase del blocco «Lista d'attesa» che afferma l'invito. D-HL (2/12): «un invito», non «un codice».
    (("A8",),
     "Per entrare serve un invito",
     "You need an invitation to get in"),
    (("B1",),
     "Su Nerina non ci sono vetrine, post né annunci a pagamento. Un'attività o un'associazione dice che cosa offre; "
     "il passero lo porta solo a chi lo sta cercando.",
     "Nerina has no shop windows, no posts and no paid listings. A business or an association says what it offers; "
     "the sparrow brings it only to people who are looking for it."),
    (("B2",),
     "Avere una pagina a nome dell'attività o dell'associazione, verificata sul registro delle imprese.",
     "Have a page in the name of your business or association, checked against the company register."),
    (("B3",),
     "Scrivere le tue Voci: quello che vendi, presti o proponi.",
     "Write your Entries: what you sell, lend or offer."),
    (("B4",),
     "Pubblicare eventi.",
     "Publish events."),
    (("B5",),
     "Ricevere messaggi dalle persone a cui una tua Voce interessa.",
     "Receive messages from people who are interested in one of your Entries."),
    # [I lavoro 12] Era ("B6", "A6"): A6 è `falsa` per la pubblicità delle aziende abbonate, ma questa frase parla solo di
    # dati ed elenchi, e il lavoro 09 l'ha trovata `vera` da sola (proposte_aziende.py:12). La sigla della pubblicità
    # resta a B8 (che esce). Domanda per Niccolò nel rapporto del lavoro 12.
    (("B6",),
     "Non vendiamo dati delle persone, né elenchi di contatti.",
     "We do not sell people's data, or contact lists."),
    (("B7",),
     "La posizione nelle proposte non si compra: nessun piano fa arrivare una Voce a chi non la sta cercando.",
     "A place among the suggestions cannot be bought: no plan sends an Entry to someone who is not looking for it."),
    (("B8", "A6"),
     "Niente pubblicità.",
     "No advertising."),
    # B9 come al §A.4 (nessuna tabella: «sezione», non «tabella»).
    (("B9",),
     "Questa sezione è una bozza e non è un'offerta. Nel pilota Nerina è gratuita e non si può comprare niente.",
     "This section is a draft and is not an offer. During the pilot Nerina is free and nothing can be bought."),
]

# Lavoro 11: le due frasi della descrizione (meta) della home, §4.1-4.2 «(A1, A4, A6)». [I] La prima porta A1, la
# seconda A4 e A6. Stanno anche in FRASI_CON_SIGLA: il controllo 10 le cerca pure nella descrizione e nel <title>.
DESCRIZIONE_HOME = [
    (("A1",),
     "Dici al passero che cosa cerchi e lui va a cercare.",
     "Tell the sparrow what you are looking for and it goes and looks."),
    (("A4", "A6"),
     "Un posto di persone verificate, senza pubblicità.",
     "A place of verified people, with no advertising."),
]
FRASI_CON_SIGLA += DESCRIZIONE_HOME

# Lavoro 12: la descrizione (meta) di «Per le aziende», §4.3-4.4. La prima frase non afferma niente del codice; la
# seconda («tutto gratuito nel pilota») è B9. Stanno anche in FRASI_CON_SIGLA per il controllo 10.
DESCRIZIONE_AZIENDE = [
    ((),
     "Che cosa può fare su Nerina un'attività o un'associazione.",
     "What a business or an association can do on Nerina."),
    (("B9",),
     "Nel pilota è tutto gratuito.",
     "Everything is free during the pilot."),
]
FRASI_CON_SIGLA += [v for v in DESCRIZIONE_AZIENDE if v[0]]


# ---------------------------------------------------------------------------------------------------------------------
# Home (lavoro 11): §4.1, §4.2 e §A.2, parola per parola. Ogni voce è (italiano, inglese). Le frasi con sigla non si
# ripetono qui: si prendono da FRASI_CON_SIGLA con frase_con_sigla(). costruisci.py lascia fuori ogni frase con una
# sigla che in affermazioni.json non è `vera` (con il suo titolo, se ne ha uno); il controllo 17 lo verifica.

def frase_con_sigla(*sigle):
    """(sigle, italiano, inglese) della prima frase di FRASI_CON_SIGLA con esattamente queste sigle (per A1 è la riga
    d'apertura: la frase A1 della descrizione sta in DESCRIZIONE_HOME, più in basso nell'elenco)."""
    for voce in FRASI_CON_SIGLA:
        if voce[0] == tuple(sigle):
            return voce
    raise KeyError(sigle)


HOME = dict(
    titolo=("Nerina", "Nerina"),
    h1=("Nerina", "Nerina"),
    # La descrizione è DESCRIZIONE_HOME (le frasi vere, nell'ordine).
    apertura=("A1",),
    # [I lavoro 11] Una sola <picture> cambia il file col tema del telefono ma non il testo alternativo: le due frasi
    # del §4.1 (mattino / sera) diventano una, togliendo solo la parte del momento del giorno (nessun aggettivo nuovo).
    alt_scena=("Un passero fermo su un tetto, davanti alle colline.",
               "A sparrow sitting still on a roof, with hills behind it."),
    # Le tre righe: (titolo, sigle della frase). La riga 2 ha due varianti, scelte da config.SENSALE.
    righe=[
        (("Scrivi", "Write"), ("A2",)),
        (("Il passero torna", "The sparrow comes back"), "SENSALE"),
        (("Resti tu a decidere", "You decide"), ("A4", "A5", "A6")),
    ],
    stato=("A7",),
    # §A.2: il blocco della lista d'attesa (c'è solo se A8 è `vera`).
    attesa_titolo=("Lista d'attesa", "Waiting list"),
    attesa_testo=("Per entrare serve un invito: per ora lo hanno solo i tester. Se vuoi sapere quando Nerina "
                  "apre, scrivi a support@nerina.eu con oggetto «Lista d'attesa».",
                  "You need an invitation to get in: for now only testers have one. If you would like to know "
                  "when Nerina opens, write to support@nerina.eu with the subject “Waiting list”."),
    attesa_href=("mailto:support@nerina.eu?subject=Lista%20d%27attesa", "mailto:support@nerina.eu?subject=Waiting%20list"),
    attesa_link=("Scrivi per la lista d'attesa", "Write to join the waiting list"),
    # Accanto al collegamento (@legale, 2/12): che cosa succede all'email. Italiano di @legale; l'inglese è la traduzione.
    attesa_nota=("Scrivendoci chiedi di essere avvisato quando c'è posto: teniamo il tuo indirizzo e il messaggio solo "
                 "per questo, al più 6 mesi, e li cancelliamo quando vuoi scrivendo a support@nerina.eu.",
                 "By writing to us you ask to be told when there is room: we keep your address and your message only "
                 "for this, for at most 6 months, and we delete them whenever you like if you write to "
                 "support@nerina.eu."),
    # Google Play con PLAY_PUBBLICA = False.
    play=("Su Google Play, per ora in prova chiusa.", "On Google Play, in closed testing for now."),
    aziende=("Per le aziende e le associazioni", "For businesses and associations"),
    aziende_href=("/aziende/", "/en/business/"),
    # Lavoro 01 del 5/12 (Niccolò): sotto l'illustrazione solo la riga A1 e due pulsanti. Le parole dei pulsanti sono
    # quelle dell'app (mobile/src/testi/it.json e en.json: account.accedi, account.iscriviti).
    accedi=("Accedi", "Sign in"),
    iscriviti=("Iscriviti", "Sign up"),
    iscriviti_href=("/lista-attesa/", "/en/waiting-list/"),
)

# Lavoro 01 del 5/12: la pagina «Iscriviti» (lista d'attesa). Nessun testo nuovo: titolo, testo, collegamento e nota sono
# quelli del blocco «Lista d'attesa» della home di prima (HOME, §A.2 e nota di @legale del 2/12); il collegamento diventa
# un pulsante.
ATTESA = dict(
    percorso=("/lista-attesa/", "/en/waiting-list/"),
    titolo=("Lista d'attesa · Nerina", "Waiting list · Nerina"),
    # Lavoro 02 del 5/12 (D-JC): il testo per il lettore di schermo di indice.txt (illustrazioni A, n. 15). In inglese
    # un testo non c'era; lavoro 02 del 6/12: la regia ha accettato la proposta (D1).
    alt_illustrazione=("Una panchina con una lanterna accesa", "A bench with a lit lantern"),
)

# Lavoro 01 del 5/12: il piè di pagina corto di home e «Iscriviti» (una riga: tre pagine legali, nomi di PIEDE).
PIEDE_CORTO = ([("/informativa/", "Informativa"), ("/termini/", "Termini"), ("/elimina-account/", "Elimina l'account")],
               [("/en/informativa/", "Privacy notice"), ("/en/terms/", "Terms"),
                ("/en/delete-account/", "Delete your account")])

# La bandiera della lingua (lavoro 01 del 5/12): una sola, quella dell'altra lingua, con il suo nome come etichetta.
LINGUE = {"it": "Italiano", "en": "English"}

# Piè di pagina (§4.1-4.2, uguale su tutte le pagine): voci (indirizzo, testo), riga dell'editore, indirizzo.
PIEDE = dict(
    voci=([("/informativa/", "Informativa"), ("/termini/", "Termini"), ("/sicurezza-minori/", "Sicurezza dei minori"),
           ("/elimina-account/", "Elimina l'account"), ("/contatti/", "Contatti"), ("/aziende/", "Per le aziende")],
          [("/en/informativa/", "Privacy notice"), ("/en/terms/", "Terms"), ("/en/child-safety/", "Child safety"),
           ("/en/delete-account/", "Delete your account"), ("/en/contact/", "Contact"),
           ("/en/business/", "For businesses")]),
    # (testo prima del collegamento, testo del collegamento, indirizzo, testo dopo)
    editore=(("Nerina è pubblicata con il nome Nerina Devs. Chi è il titolare del trattamento è scritto nell'",
              "informativa", "/informativa/#chi-tratta-i-dati", "."),
             ("Nerina is published under the name Nerina Devs. The data controller is named in the ",
              "privacy policy", "/en/informativa/#who-processes-the-data", ".")),
    indirizzo=(("Erbusco (BS)", "support@nerina.eu", "PEC nerinanetwork@pec.it"),
               ("Erbusco (BS), Italy", "support@nerina.eu", "PEC nerinanetwork@pec.it")),
)


# ---------------------------------------------------------------------------------------------------------------------
# «Per le aziende» (lavoro 12): §4.3, §4.4 e §A.4, parola per parola. Le frasi con sigla si prendono da FRASI_CON_SIGLA;
# costruisci.py lascia fuori ogni frase la cui sigla non è `vera` in affermazioni.json e, se di un elenco non resta
# niente, anche il suo titolo (il controllo 18 lo verifica).
AZIENDE = dict(
    titolo=("Per le aziende e le associazioni · Nerina", "For businesses and associations · Nerina"),
    h1=("Per le aziende e le associazioni", "For businesses and associations"),
    # La descrizione è DESCRIZIONE_AZIENDE (le frasi senza sigla o vere, nell'ordine).
    apertura=("B1",),
    # (titolo, [sigle di ogni voce dell'elenco])
    elenchi=[
        (("Che cosa puoi fare oggi", "What you can do today"), [("B2",), ("B3",), ("B4",), ("B5",)]),
        (("Che cosa non facciamo", "What we do not do"), [("B6",), ("B7",), ("B8", "A6")]),
    ],
    # §A.4: titolo con l'etichetta, avviso B9 e frase del prezzo personalizzato (nessuna tabella, nessun importo).
    prezzi_titolo=("Prezzi", "Prices"),
    prezzi_etichetta=("Bozza", "Draft"),
    prezzi_sigle=("B9",),
    scrivici_titolo=("Scrivici", "Write to us"),
    # (testo prima del collegamento, collegamento, testo dopo): B11, nessuna sigla.
    scrivici=(("Se hai un'attività o un'associazione e vuoi provare Nerina nel pilota, scrivi a ", "support@nerina.eu", "."),
              ("If you run a business or an association and would like to try Nerina during the pilot, write to ",
               "support@nerina.eu", ".")),
    scrivici_href="mailto:support@nerina.eu",
)
