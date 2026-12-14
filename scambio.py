"""
Ciechino, la classifica che si scambia (D38): il file esportato, cifrato e sigillato, la sua lettura e le parole della mail che lo porta.
Autori: Gabriele Battaglia (IZ4APU) & ClaudIA (Claude Opus 5.5, UltraCode).
Nasce il 2026-12-14 con la 2.5.0, su richiesta di Gabriele: Esporta la classifica scrive tutta la
classifica in un file che nessuno può leggere né modificare, e prepara una mail con l'oggetto
Ciechino top 100 e il file allegato, che chi gioca completa e spedisce; Importa una classifica legge
il file di un altro e, se il sigillo è intatto, ne fonde le voci con la propria classifica, nei posti
che ci sono, con classifica.unisci.
Il file è fatto così: l'intestazione MAGIA col numero del formato, sedici byte a caso, il contenuto
cifrato e trentadue byte di sigillo. Il contenuto è il JSON {"formato", "programma", "versione",
"posti", "esportata", "voci"} compresso con zlib; la cifratura è il flusso SHAKE-256 della chiave di
cifratura e dei byte a caso, in XOR; il sigillo è l'HMAC-SHA256 della chiave di firma
sull'intestazione, i byte a caso e il cifrato, e si controlla prima di decifrare, a tempo costante. Le
due chiavi vengono dal SEGRETO che sta qui: chi studia il codice, che è pubblico, potrebbe rifarle, e
Gabriele l'ha accettato il 14 dicembre 2026; tutti gli altri, aprendo o ritoccando il file con un altro
programma, lo rovinano, e l'importazione lo rifiuta. Tutto con la libreria standard, senza dipendenze
nuove. Le voci viaggiano senza il segno di importata: chi le riceve le segna da sé.
"""

import contextlib
import hashlib
import hmac
import json
import os
import zlib
from datetime import datetime

import classifica
import costanti
import percorsi
from lingua import _, plurale

# L'inizio di ogni file di classifica di Ciechino, e il numero del suo formato.
MAGIA = b"CIECHINO-TOP\x00"
FORMATO = 1
ESTENSIONE = ".ciechino"
BYTE_A_CASO = 16
LUNGHEZZA_DEL_SIGILLO = 32
# Un file di cento voci pesa pochi kilobyte: oltre questi limiti non è una classifica, e non si legge
# tutto in memoria, né si decomprime senza fine.
MASSIMO_DEL_FILE = 1_000_000
MASSIMO_DEL_CONTENUTO = 4_000_000
# Il segreto da cui nascono le due chiavi, scelto a caso il 14 dicembre 2026. Cambiarlo rende illeggibili
# tutti i file già esportati.
SEGRETO = bytes.fromhex("13727387ddc3988161bcbdf6281696b17fa58cf4d706184b30d0c86ae4d3095f")
_CHIAVE_DI_CIFRATURA = hashlib.sha256(b"Ciechino, cifratura della classifica" + SEGRETO).digest()
_CHIAVE_DI_FIRMA = hashlib.sha256(b"Ciechino, sigillo della classifica" + SEGRETO).digest()


class FileNonValido(ValueError):
    """Un file che non è una classifica di Ciechino, o che è stato rovinato o modificato; il messaggio
    dice perché, tradotto, da scrivere dopo i due punti."""


def _intestazione():
    return MAGIA + bytes([FORMATO])


def _flusso(byte_a_caso, quanti):
    return hashlib.shake_256(_CHIAVE_DI_CIFRATURA + byte_a_caso).digest(quanti)


def _xor(dati, flusso):
    quanti = len(dati)
    return (int.from_bytes(dati, "big") ^ int.from_bytes(flusso, "big")).to_bytes(quanti, "big")


def _sigillo(dati):
    return hmac.new(_CHIAVE_DI_FIRMA, dati, hashlib.sha256).digest()


def nome_del_file(oggi=None):
    """Il nome del file esportato: Ciechino top 100 e la data, come Ciechino top 100 2026-12-14.ciechino."""
    giorno = (oggi or datetime.now()).date().isoformat()
    return f"{costanti.NOME} top {costanti.POSTI_IN_CLASSIFICA} {giorno}{ESTENSIONE}"


def percorso_d_esportazione(oggi=None):
    """Il file esportato sta accanto ai dati di Ciechino, e quello dello stesso giorno si sostituisce."""
    return percorsi.percorso_dati(nome_del_file(oggi))


def sigilla(voci, adesso=None, byte_a_caso=None):
    """I byte del file con le voci, cifrate e sigillate; byte_a_caso è per le prove."""
    contenuto = {"formato": FORMATO, "programma": costanti.NOME, "versione": costanti.VERSIONE, "posti": costanti.POSTI_IN_CLASSIFICA,
                 "esportata": (adesso or datetime.now()).isoformat(timespec="seconds"),
                 "voci": [{chiave: valore for chiave, valore in voce.items() if chiave != classifica.CAMPO_IMPORTATA} for voce in voci]}
    compresso = zlib.compress(json.dumps(contenuto, ensure_ascii=False).encode("utf-8"), 9)
    casuali = os.urandom(BYTE_A_CASO) if byte_a_caso is None else byte_a_caso
    corpo = _intestazione() + casuali + _xor(compresso, _flusso(casuali, len(compresso)))
    return corpo + _sigillo(corpo)


def esporta(voci, percorso, adesso=None):
    """Scrive il file della classifica, prima in un .tmp e poi al suo posto, così un file a metà non
    resta mai; solleva OSError se il disco non lo permette."""
    dati = sigilla(voci, adesso)
    provvisorio = percorso + ".tmp"
    try:
        with open(provvisorio, "wb") as file:
            file.write(dati)
        os.replace(provvisorio, percorso)
    except OSError:
        with contextlib.suppress(OSError):
            os.remove(provvisorio)
        raise
    return percorso


def apri(dati):
    """Le voci di un file di classifica, pulite e ordinate, senza il segno di importata; solleva
    FileNonValido se il file non è una classifica di Ciechino o se il sigillo non torna."""
    intestazione = _intestazione()
    if not dati.startswith(MAGIA):
        raise FileNonValido(_("non è una classifica di Ciechino"))
    if not dati.startswith(intestazione):
        raise FileNonValido(_("è una classifica di una versione di Ciechino più nuova: aggiorna Ciechino e riprova"))
    if len(dati) < len(intestazione) + BYTE_A_CASO + LUNGHEZZA_DEL_SIGILLO:
        raise FileNonValido(_("il file è rovinato o è stato modificato"))
    corpo, sigillo = dati[:-LUNGHEZZA_DEL_SIGILLO], dati[-LUNGHEZZA_DEL_SIGILLO:]
    if not hmac.compare_digest(_sigillo(corpo), sigillo):
        raise FileNonValido(_("il file è rovinato o è stato modificato"))
    casuali = corpo[len(intestazione):len(intestazione) + BYTE_A_CASO]
    cifrato = corpo[len(intestazione) + BYTE_A_CASO:]
    try:
        decompressore = zlib.decompressobj()
        testo = decompressore.decompress(_xor(cifrato, _flusso(casuali, len(cifrato))), MASSIMO_DEL_CONTENUTO)
        if decompressore.unconsumed_tail:
            raise FileNonValido(_("il file è troppo grande per essere una classifica"))
        contenuto = json.loads(testo.decode("utf-8"))
        voci = classifica.voci_del_file(contenuto)
    except (zlib.error, UnicodeDecodeError, ValueError, RecursionError) as errore:
        if isinstance(errore, FileNonValido):
            raise
        raise FileNonValido(_("il file è rovinato o è stato modificato")) from errore
    return [{chiave: valore for chiave, valore in voce.items() if chiave != classifica.CAMPO_IMPORTATA} for voce in voci]


def importa(percorso):
    """Le voci del file di classifica in percorso; solleva FileNonValido, o OSError se non si legge."""
    if os.path.getsize(percorso) > MASSIMO_DEL_FILE:
        raise FileNonValido(_("il file è troppo grande per essere una classifica"))
    with open(percorso, "rb") as file:
        return apri(file.read(MASSIMO_DEL_FILE + 1))


def resoconto_dell_importazione(conti):
    """Quel che è successo importando, dai conti di classifica.unisci, in una frase."""
    # Traduttori: l'inizio del resoconto di Importa una classifica; seguono, dopo i due punti, quante voci entrano e le altre.
    testa = plurale(conti["lette"], "Il file porta {n} voce", "Il file porta {n} voci")
    if conti["entrate"]:
        parti = [plurale(conti["entrate"], "{n} entra in classifica", "{n} entrano in classifica")]
    else:
        parti = [_("nessuna entra in classifica")]
    if conti["doppioni"]:
        parti.append(plurale(conti["doppioni"], "{n} c'era già", "{n} c'erano già"))
    if conti["fuori"]:
        parti.append(plurale(conti["fuori"], "{n} resta oltre l'ultimo posto", "{n} restano oltre l'ultimo posto"))
    if conti["uscite"]:
        # Traduttori: le voci che c'erano e che escono di classifica per far posto a quelle importate.
        parti.append(plurale(conti["uscite"], "per far loro posto ne esce {n} di quelle che c'erano", "per far loro posto ne escono {n} di quelle che c'erano"))
    return f"{testa}: {', '.join(parti)}."


# La mail. Le parole sono qui, come quelle del PUB in pub.py; la finestra che la prepara senza il MAPI è
# finestra_mail di GBwx, coi pulsanti di pub.PULSANTI.

PASSI_DELLA_MAIL = 4


def mail_della_classifica(percorso, quante):
    """
    Le parole della mail che porta il file della classifica: senza destinatario, che sceglie chi
    gioca, con l'oggetto Ciechino top 100, un testo breve che dice come importarla, e i passi per chi
    non ha un programma di posta, col percorso del file da allegare.
    """
    # Traduttori: l'oggetto della mail con la classifica esportata; {posti} è il numero dei posti in classifica, 100.
    oggetto = _("Ciechino top {posti}").format(posti=costanti.POSTI_IN_CLASSIFICA)
    voci = plurale(quante, "{n} voce", "{n} voci")
    corpo = "\n".join((
        # Traduttori: {voci} è come «37 voci».
        _("In allegato la mia classifica di Ciechino, il tiro a segno a orecchio: {voci}.").format(voci=voci),
        _("Per vederla accanto alla tua salva l'allegato, poi in Ciechino scegli Importa una classifica, nel menu Partita."),
    ))
    file = os.path.basename(percorso)
    cartella = os.path.dirname(percorso)
    return {
        "titolo": _("Esporta la classifica"),
        "destinatario": "",
        "oggetto": oggetto,
        "corpo": corpo,
        "spiegazione": "\n".join((
            # {programma} lo riempie finestra_mail di GBwx con il nome del programma di posta: qui il segnaposto resta com'è.
            # Traduttori: {programma} è il programma di posta, come Outlook o Thunderbird; {oggetto} l'oggetto della mail.
            _("Il pulsante Apri nel programma di posta prepara in {programma} una mail con l'oggetto {oggetto}: il destinatario lo scegli tu.").format(
                programma="{programma}", oggetto=oggetto),
            # Traduttori: {file} è il nome del file della classifica, {cartella} la cartella in cui sta.
            _("Allegale il file {file}, che sta nella cartella {cartella}: il suo percorso è già negli appunti, da incollare nella finestra Allega "
              "del programma di posta.").format(file=file, cartella=cartella),
            _("Poi spediscila tu: Ciechino non spedisce niente da solo. Se la bozza non compare, torna qui e scegli Passo per passo."),
        )),
        "passi": (
            # Traduttori: {totale} è il numero dei passi, 4; il campo A è quello del destinatario della mail.
            (_("Passo 1 di {totale}. Scrivi una mail nuova nella tua posta, per esempio nella webmail del browser, scrivi nel campo A l'indirizzo di "
               "chi la riceve, e incolla nel campo Oggetto quello che ho copiato negli appunti; poi torna qui e premi OK. L'oggetto è questo:").format(
                totale=PASSI_DELLA_MAIL), oggetto),
            (_("Passo 2 di {totale}. Incolla nel testo della mail quello che ho copiato negli appunti, poi torna qui e premi OK. Il testo è questo:").format(
                totale=PASSI_DELLA_MAIL), corpo),
            (_("Passo 3 di {totale}. Allega alla mail il file della classifica: nella tua posta scegli Allega, o Aggiungi allegato, e nel campo del "
               "nome del file incolla il percorso che ho copiato negli appunti; poi torna qui e premi OK. Il percorso è questo:").format(
                totale=PASSI_DELLA_MAIL), percorso),
            # Traduttori: {totale} è il numero dei passi, 4: questo è l'ultimo.
            (_("Passo {totale} di {totale}. Spedisci la mail. OK chiude questa finestra.").format(totale=PASSI_DELLA_MAIL), None),
        ),
    }
