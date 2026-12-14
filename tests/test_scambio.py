"""
Le prove di scambio.py (D38): il file della classifica cifrato e sigillato, la sua lettura, il resoconto dell'importazione e la mail.
Autori: Gabriele Battaglia (IZ4APU) & ClaudIA (Claude Opus 5.5, UltraCode).
Nasce il 2026-12-14 con la 2.5.0. Il conftest dirotta la cartella del programma in una cartella
temporanea, che le prove ricevono come cartella_di_prova.
"""

import os
import zlib
from datetime import datetime

import pytest

import classifica
import costanti
import scambio

ADESSO = datetime(2026, 12, 14, 21, 30)


def voce(nome, punteggio, data="2026-11-10T12:00:00", **altro):
    return {"nome": nome, "punteggio": punteggio, "data": data, "livello": 3, "tiri": 22, "centri": 12, "durata_s": 315.4, "precisione_globale": 0.6125,
            **altro}


def voci_di_prova():
    return [voce("Gabry", 9000, partita=12), voce("Ginny", 7000, "2026-11-12T08:15:00", partita=3, importata=True), voce("Bruno", 4000)]


def test_il_file_si_riapre_con_le_stesse_voci_senza_il_segno_di_importata():
    dati = scambio.sigilla(voci_di_prova(), ADESSO)
    assert dati.startswith(scambio.MAGIA + bytes([scambio.FORMATO]))
    attese = [{chiave: valore for chiave, valore in v.items() if chiave != classifica.CAMPO_IMPORTATA} for v in voci_di_prova()]
    assert scambio.apri(dati) == attese


def test_il_file_non_si_legge_in_chiaro_e_cambia_a_ogni_esportazione():
    uno, due = scambio.sigilla(voci_di_prova(), ADESSO), scambio.sigilla(voci_di_prova(), ADESSO)
    assert uno != due
    for dati in (uno, due):
        for parola in (b"Gabry", b"Ginny", b"punteggio", b"9000"):
            assert parola not in dati
    # Nemmeno decomprimendo quel che segue l'intestazione si trova il testo: è cifrato prima.
    with pytest.raises(zlib.error):
        zlib.decompress(uno[len(scambio.MAGIA) + 1 + scambio.BYTE_A_CASO:-scambio.LUNGHEZZA_DEL_SIGILLO])


def test_ogni_byte_cambiato_fa_rifiutare_il_file():
    dati = scambio.sigilla(voci_di_prova(), ADESSO)
    intestazione = len(scambio.MAGIA) + 1
    for posizione in range(intestazione, len(dati)):
        rovinato = bytearray(dati)
        rovinato[posizione] ^= 0x01
        with pytest.raises(scambio.FileNonValido, match="rovinato o è stato modificato"):
            scambio.apri(bytes(rovinato))


def test_i_file_che_non_sono_classifiche():
    dati = scambio.sigilla(voci_di_prova(), ADESSO)
    for estraneo in (b"", b"ciao", b"{\"voci\": []}", b"PK\x03\x04" + dati[4:]):
        with pytest.raises(scambio.FileNonValido, match="non è una classifica di Ciechino"):
            scambio.apri(estraneo)
    with pytest.raises(scambio.FileNonValido, match="versione di Ciechino più nuova"):
        scambio.apri(scambio.MAGIA + bytes([scambio.FORMATO + 1]) + dati[len(scambio.MAGIA) + 1:])
    for tagliato in (dati[:len(scambio.MAGIA) + 1], dati[:40], dati[:-1]):
        with pytest.raises(scambio.FileNonValido, match="rovinato o è stato modificato"):
            scambio.apri(tagliato)


def test_un_sigillo_giusto_su_un_contenuto_sbagliato(monkeypatch):
    # Chi avesse le chiavi e sigillasse un contenuto che non è una classifica: il file si rifiuta lo stesso.
    monkeypatch.setattr(scambio.json, "dumps", lambda contenuto, **opzioni: "[1, 2, 3]")
    dati = scambio.sigilla(voci_di_prova(), ADESSO)
    monkeypatch.undo()
    with pytest.raises(scambio.FileNonValido, match="rovinato o è stato modificato"):
        scambio.apri(dati)


def test_le_voci_rovinate_del_file_si_scartano_e_le_altre_restano_in_ordine():
    voci = [voce("Bruno", 4000), {"nome": "", "punteggio": 10}, voce("Gabry", 9000), voce("X", -5)]
    assert [v["nome"] for v in scambio.apri(scambio.sigilla(voci, ADESSO))] == ["Gabry", "Bruno"]


def test_esporta_scrive_il_file_e_lo_sostituisce(cartella_di_prova):
    percorso = scambio.percorso_d_esportazione(ADESSO)
    assert os.path.basename(percorso) == "Ciechino top 100 2026-12-14.ciechino"
    assert os.path.dirname(percorso) == str(cartella_di_prova)
    assert scambio.esporta(voci_di_prova(), percorso, ADESSO) == percorso
    assert [v["nome"] for v in scambio.importa(percorso)] == ["Gabry", "Ginny", "Bruno"]
    scambio.esporta([voce("Ada", 50)], percorso, ADESSO)
    assert [v["nome"] for v in scambio.importa(percorso)] == ["Ada"]
    assert sorted(os.listdir(cartella_di_prova)) == ["Ciechino top 100 2026-12-14.ciechino"]


def test_un_file_troppo_grande_non_si_legge(cartella_di_prova):
    percorso = str(cartella_di_prova / "grande.ciechino")
    with open(percorso, "wb") as file:
        file.write(scambio.MAGIA + b"\x00" * scambio.MASSIMO_DEL_FILE)
    with pytest.raises(scambio.FileNonValido, match="troppo grande"):
        scambio.importa(percorso)


def test_il_resoconto_dell_importazione():
    conti = {"lette": 37, "entrate": 30, "doppioni": 5, "fuori": 2, "uscite": 4}
    assert scambio.resoconto_dell_importazione(conti) == ("Il file porta 37 voci: 30 entrano in classifica, 5 c'erano già, 2 restano oltre l'ultimo "
                                                           "posto, per far loro posto ne escono 4 di quelle che c'erano.")
    conti = {"lette": 1, "entrate": 0, "doppioni": 1, "fuori": 0, "uscite": 0}
    assert scambio.resoconto_dell_importazione(conti) == "Il file porta 1 voce: nessuna entra in classifica, 1 c'era già."
    conti = {"lette": 2, "entrate": 1, "doppioni": 0, "fuori": 1, "uscite": 1}
    assert scambio.resoconto_dell_importazione(conti) == ("Il file porta 2 voci: 1 entra in classifica, 1 resta oltre l'ultimo posto, per far loro "
                                                          "posto ne esce 1 di quelle che c'erano.")


def test_la_mail_della_classifica(cartella_di_prova):
    percorso = scambio.percorso_d_esportazione(ADESSO)
    mail = scambio.mail_della_classifica(percorso, 37)
    assert mail["destinatario"] == "" and mail["oggetto"] == f"Ciechino top {costanti.POSTI_IN_CLASSIFICA}" == "Ciechino top 100"
    assert "37 voci" in mail["corpo"] and "Importa una classifica" in mail["corpo"]
    # {programma} resta per finestra_mail; il file e la cartella sono detti nella spiegazione.
    assert "{programma}" in mail["spiegazione"] and os.path.basename(percorso) in mail["spiegazione"] and str(cartella_di_prova) in mail["spiegazione"]
    passi = mail["passi"]
    assert len(passi) == scambio.PASSI_DELLA_MAIL == 4
    assert [testo for _istruzione, testo in passi] == [mail["oggetto"], mail["corpo"], percorso, None]
    assert all(istruzione.startswith(f"Passo {numero} di 4.") for numero, (istruzione, _testo) in enumerate(passi, 1))
