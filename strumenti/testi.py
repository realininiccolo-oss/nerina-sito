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
    # §A.2: la frase del blocco «Lista d'attesa» che afferma il codice d'invito.
    (("A8",),
     "Per entrare serve un codice d'invito",
     "You need an invitation code to get in"),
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
    (("B6", "A6"),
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
