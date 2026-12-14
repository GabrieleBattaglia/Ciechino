"""
Le prove di statistiche.py: i conti, i primati, le ultime partite, il file con le sue copie e la pagina; dalla
0.11.8 il massimo preso con lo spazio con la chiave sua e il proiettile perduto nella media come 0%.
Autori: Gabriele Battaglia (IZ4APU) & ClaudIA (Claude Opus 5.5, UltraCode).
Nasce il 2026-11-19 con la 0.1.0. Il conftest dirotta la cartella del programma in una cartella
temporanea; l'orologio delle statistiche è finto, così le date delle righe sono note.
Dalla 2.0.0 la mira manuale di D29: mira(parametro, valore) conta i valori allo sparo in manuali, e in ai_capi
quelli rimasti a un capo della scala; mira_sparata conta le mire finite col colpo, i loro secondi e i tasti
premuti; i conti delle scivolate restano, detti «prima della 2.0.0»; il primato della precisione globale media
vale dalle partite di almeno TIRI_PER_IL_PRIMATO_DELLA_MEDIA tiri, non più COLPI_INIZIALI, che D30 ha alzato.
"""

import ast
import json
import re
from datetime import datetime
from pathlib import Path

import costanti
import statistiche


class Orologio:
    """Un orologio che va avanti a mano."""

    def __init__(self, quando=datetime(2026, 11, 19, 18, 3)):
        self.quando = quando

    def __call__(self):
        return self.quando


def esito(colpito=True, **altro):
    base = {"colpito": colpito, "bonus": False, "forma": "seno", "mobile": False, "precisione": 0.5 if colpito else None, "punti": 150 if colpito else 0,
            "distanza_dal_vicino": 1.25, "serie": 1 if colpito else 0}
    return {**base, **altro}


def nuove():
    return statistiche.Statistiche(ora=Orologio())


def test_nuove_statistiche_a_zero():
    s = nuove()
    assert s.dati["formato"] == costanti.FORMATO_STATISTICHE
    assert all(v == 0 for v in s.dati["conti"].values())
    assert set(s.dati["mira"]) == set(costanti.PARAMETRI)
    assert set(s.dati["forme"]) == set(costanti.FORME_LFO)
    assert s.dati["dal"] == "2026-11-19T18:03:00"


def test_conta_e_suono():
    s = nuove()
    s.conta("partite_iniziate")
    s.conta("colpi_guadagnati", 10)
    s.conta("chiave_nuova", 2)
    s.conta("secondi_strani", 0.25)
    s.suono("sparo")
    s.suono("sparo")
    s.suono("colpito")
    assert s.dati["conti"]["partite_iniziate"] == 1
    assert s.dati["conti"]["colpi_guadagnati"] == 10
    assert s.dati["conti"]["chiave_nuova"] == 2
    assert s.dati["conti"]["secondi_strani"] == 0.25
    assert s.dati["suoni"] == {"sparo": 2, "colpito": 1}


def test_tiri_e_primati():
    s = nuove()
    assert s.tiro((0.5, 0.4, 0.8), esito(serie=1, precisione=0.5)) == []
    assert s.tiro((0.6, 0.4, 0.8), esito(serie=2, precisione=0.9, punti=300, forma="quadra", mobile=True, distanza_dal_vicino=0.3)) == [
        "precisione", "punti_in_un_tiro", "vicino", "serie"]
    battuti = s.tiro((0.1, 0.1, 0.1), esito(colpito=False, distanza_dal_vicino=2.0))
    assert battuti == []
    assert s.tiro(None, esito(colpito=False, distanza_dal_vicino=0.8)) == ["mancato"]
    conti = s.dati["conti"]
    assert (conti["tiri"], conti["centri"], conti["tiri_a_vuoto"], conti["punti"]) == (4, 2, 2, 450)
    assert s.dati["forme"]["seno"]["colpiti"] == 1 and s.dati["forme"]["quadra"]["colpiti"] == 1
    assert s.dati["moto"]["fermi"]["colpiti"] == 1 and s.dati["moto"]["mobili"]["colpiti"] == 1
    assert s.dati["primati"]["serie"]["valore"] == 2
    assert s.dati["primati"]["precisione"]["valore"] == 0.9
    assert s.dati["primati"]["vicino"]["valore"] == 0.3
    assert s.dati["primati"]["mancato"]["valore"] == 0.8
    assert s.dati["somme"]["centri_misurati"] == 2
    assert s.dati["mira"]["direzione"]["nei_centri"] == 2
    assert abs(s.dati["mira"]["direzione"]["somma_nei_centri"] - 1.1) < 1e-9


def test_tiro_bonus_e_valori_per_parametro():
    s = nuove()
    s.tiro({"alzo": 0.25}, esito(bonus=True))
    assert s.dati["conti"]["bonus_colpiti"] == 1
    assert s.dati["mira"]["alzo"]["nei_centri"] == 1
    assert s.dati["mira"]["direzione"]["nei_centri"] == 0


def test_tiro_con_esito_sbagliato_non_solleva():
    s = nuove()
    s.tiro("niente", "niente")
    s.tiro((1, 2), {"colpito": True, "precisione": "alta", "punti": None, "distanza_dal_vicino": float("nan"), "serie": -1})
    assert s.dati["conti"]["tiri"] == 2
    assert s.dati["conti"]["centri"] == 1


def test_mira_manuale_istogramma_e_media():
    """D29: ogni valore della mira manuale allo sparo si conta in manuali, con la sua fascia e la sua somma; quelli rimasti al
    minimo o al massimo anche in ai_capi. Un valore fuori scala si tiene nei capi; uno che non è un numero non si conta."""
    s = nuove()
    s.mira("direzione", 0.0)
    s.mira("direzione", 0.55)
    s.mira("direzione", 0.58)
    s.mira("direzione", 1.0)
    for sbagliato in (None, "alto", float("nan"), True):
        s.mira("direzione", sbagliato)
    s.mira("potenza", 1.7)
    s.mira("alzo", -0.2)
    s.mira("alzo", 0.999)
    m = s.dati["mira"]["direzione"]
    assert (m["manuali"], m["ai_capi"]) == (4, 2)
    # I conti delle scivolate non si accrescono più.
    assert (m["minimo"], m["scelto"], m["massimo_con_lo_spazio"], m["massimo"]) == (0, 0, 0, 0)
    assert m["classi"] == [1, 0, 0, 0, 0, 2, 0, 0, 0, 1]
    assert abs(m["somma"] - 2.13) < 1e-9
    potenza, alzo = s.dati["mira"]["potenza"], s.dati["mira"]["alzo"]
    assert (potenza["manuali"], potenza["ai_capi"], potenza["classi"][-1], potenza["somma"]) == (1, 1, 1, 1.0)
    # Il quasi massimo non è un capo: ai capi resta soltanto quello tenuto a zero.
    assert (alzo["manuali"], alzo["ai_capi"], alzo["classi"][0], alzo["classi"][-1]) == (2, 1, 1, 1)


def test_le_mire_sparate_coi_secondi_e_i_tasti():
    """D29: mira_sparata conta ogni mira finita col colpo in mire_sparate, somma i suoi secondi per il tempo medio e i tasti premuti
    in tasti_della_mira; secondi e tasti che non sono numeri positivi non entrano nelle somme. Le mire scadute le conta la partita."""
    s = nuove()
    s.mira_sparata(12.5, 4)
    s.mira_sparata(30.0, 3, scaduta=True)
    s.mira_sparata(None, 2.6)
    s.mira_sparata(-1.0, -2)
    conti, somme = s.dati["conti"], s.dati["somme"]
    assert (conti["mire_sparate"], conti["tasti_della_mira"], conti["mire_scadute"]) == (4, 10, 0)
    assert somme["secondi_di_mira"] == 42.5
    # Un file di prima della 2.0.0, senza la somma dei secondi, si legge da zero, e la somma si rilegge uguale.
    grezzi = json.loads(json.dumps(s.dati))
    assert statistiche.Statistiche(dati=grezzi).dati["somme"]["secondi_di_mira"] == 42.5
    del grezzi["somme"]["secondi_di_mira"]
    assert statistiche.Statistiche(dati=grezzi).dati["somme"]["secondi_di_mira"] == 0.0


def test_bersagli_apparsi():
    s = nuove()
    s.bersaglio_apparso("seno", False, False)
    s.bersaglio_apparso("deriva", True, True)
    s.bersaglio_apparso("forma_futura", True, False)
    assert s.dati["forme"]["seno"]["apparsi"] == 1
    assert s.dati["forme"]["forma_futura"]["apparsi"] == 1
    assert s.dati["moto"]["mobili"]["apparsi"] == 2
    assert s.dati["conti"]["bonus_apparsi"] == 1
    # Senza la portante il timbro non si conta: le chiamate di prima di D18 restano valide.
    assert all(coppia == {"apparsi": 0, "colpiti": 0} for coppia in s.dati["portanti"].values())


def test_ogni_forma_e_ogni_timbro_hanno_il_loro_nome():
    """D9 e D18: le dodici forme dell'LFO e i quattro timbri passano da _, con i nomi del manuale."""
    assert set(statistiche.NOMI_DELLE_FORME) == set(costanti.FORME_LFO)
    assert set(statistiche.NOMI_DELLE_PORTANTI) == set(costanti.BERSAGLIO_PORTANTI)
    assert statistiche.NOMI_DELLE_FORME["gradini"] == "scala a gradini" and statistiche.NOMI_DELLE_FORME["doppia"] == "onda doppia"


def test_i_timbri_dei_bersagli_apparsi_e_colpiti():
    """D18: ogni bersaglio ha un timbro a caso, e le statistiche lo contano, apparsi e colpiti, timbro per timbro."""
    s = nuove()
    assert set(s.dati["portanti"]) == set(costanti.BERSAGLIO_PORTANTI)
    s.bersaglio_apparso("seno", False, False, portante="organo")
    s.bersaglio_apparso("trillo", False, True, portante="sega_morbida")
    s.bersaglio_apparso("gradini", True, False, portante="organo")
    s.tiro((0.5, 0.5, 0.5), esito(forma="trillo", portante="sega_morbida", bonus=True))
    s.tiro((0.5, 0.5, 0.5), esito(colpito=False))
    assert s.dati["portanti"]["organo"] == {"apparsi": 2, "colpiti": 0}
    assert s.dati["portanti"]["sega_morbida"] == {"apparsi": 1, "colpiti": 1}
    righe = s.righe()
    assert "Timbro organo: 2 apparsi, 0 colpiti, 0%." in righe
    assert "Timbro sega morbida: 1 apparso, 1 colpito, 100%." in righe
    assert not any(r.startswith("Timbro seno") for r in righe)
    assert "Forma trillo: 1 apparso, 1 colpito, 100%." in righe and "Forma scala a gradini: 1 apparso, 0 colpiti, 0%." in righe
    # I timbri vengono dopo le forme, nella sezione dei bersagli.
    assert righe.index("Timbro organo: 2 apparsi, 0 colpiti, 0%.") > righe.index("Forma trillo: 1 apparso, 1 colpito, 100%.")
    # Un file di prima di D18, senza i timbri, si legge e li parte da zero; un timbro sconosciuto resta.
    grezzi = dict(s.dati)
    del grezzi["portanti"]
    assert statistiche.Statistiche(dati=grezzi).dati["portanti"]["organo"] == {"apparsi": 0, "colpiti": 0}
    grezzi["portanti"] = {"futuro": {"apparsi": 2, "colpiti": "tanti"}}
    assert statistiche.Statistiche(dati=grezzi).dati["portanti"]["futuro"] == {"apparsi": 2, "colpiti": 0}


def test_partita_finita_e_ultime_partite():
    orologio = Orologio()
    s = statistiche.Statistiche(ora=orologio)
    assert s.partita_finita({"punteggio": 1230, "livello": 3, "tiri": 20, "centri": 12, "durata_s": 252.0, "motivo": "abbandonata"}) == []
    assert s.partita_finita({"punteggio": 2000, "livello": 2, "tiri": 30, "centri": 11, "durata_s": 100.0, "motivo": "riserva_vuota"}) == ["punteggio"]
    assert s.dati["conti"]["partite_abbandonate"] == 1 and s.dati["conti"]["partite_finite"] == 1
    assert s.dati["tempo_di_gioco"] == 352.0
    assert s.dati["primati"]["livello"]["valore"] == 3
    for i in range(costanti.ULTIME_PARTITE + 3):
        s.partita_finita({"punteggio": i, "livello": 1, "tiri": 1, "centri": 0, "durata_s": 1.0, "motivo": "riserva_vuota"})
    assert len(s.dati["ultime"]) == costanti.ULTIME_PARTITE
    assert s.dati["ultime"][-1]["punteggio"] == costanti.ULTIME_PARTITE + 2
    s.partita_finita(None)
    assert s.dati["ultime"][-1]["motivo"] == "riserva_vuota"


def test_salva_e_carica(cartella_di_prova):
    s, avviso = statistiche.Statistiche.carica(ora=Orologio())
    assert avviso is None
    assert s.dati["conti"]["avvii"] == 1
    s.tiro((0.5, 0.5, 0.5), esito())
    s.partita_finita({"punteggio": 150, "livello": 1, "tiri": 1, "centri": 1, "durata_s": 30.0, "motivo": "abbandonata"})
    s.suono("sparo")
    assert s.salva()
    file = cartella_di_prova / costanti.FILE_STATISTICHE
    assert json.loads(file.read_text(encoding="utf-8"))["salvato"] == "2026-11-19T18:03:00"
    di_nuovo, avviso = statistiche.carica()
    assert avviso is None
    assert di_nuovo.dati["conti"]["avvii"] == 2
    assert di_nuovo.dati["conti"]["tiri"] == 1
    assert di_nuovo.dati["suoni"] == {"sparo": 1}
    assert di_nuovo.dati["ultime"] == s.dati["ultime"]
    senza_avvio, _avviso = statistiche.Statistiche.carica(avvio=False)
    assert senza_avvio.dati["conti"]["avvii"] == 1


def test_file_rovinato_ripiega_sulla_copia(cartella_di_prova):
    s, _avviso = statistiche.carica()
    s.conta("tiri", 7)
    assert s.salva()
    assert s.salva()
    file = cartella_di_prova / costanti.FILE_STATISTICHE
    file.write_text("[rotto", encoding="utf-8")
    letto, avviso = statistiche.carica(avvio=False)
    assert letto.dati["conti"]["tiri"] == 7
    assert "copia di riserva" in avviso
    assert (cartella_di_prova / (costanti.FILE_STATISTICHE + ".illeggibile")).read_text(encoding="utf-8") == "[rotto"
    # Il file torna al suo posto dalla copia, e il caricamento seguente non ha niente da dire.
    assert json.loads(file.read_text(encoding="utf-8"))["conti"]["tiri"] == 7
    assert (cartella_di_prova / (costanti.FILE_STATISTICHE + ".bak")).exists()
    di_nuovo, avviso = statistiche.carica(avvio=False)
    assert avviso is None and di_nuovo.dati["conti"]["tiri"] == 7


def test_intero_enorme_non_solleva(cartella_di_prova):
    enorme = 10 ** 400
    grezzi = {"conti": {"tiri": enorme, "centri": 3}, "tempo_di_gioco": enorme, "somme": {"punteggi": enorme},
              "primati": {"punteggio": {"valore": enorme, "quando": "2026-11-18T10:00:00"}}, "suoni": {"sparo": enorme, "colpito": 2},
              "mira": {"alzo": {"minimo": enorme, "classi": [enorme] * statistiche.CLASSI}}, "forme": {"seno": {"apparsi": enorme}},
              "ultime": [{"quando": "2026-11-18T10:00:00", "punteggio": enorme, "durata_s": enorme}]}
    (cartella_di_prova / costanti.FILE_STATISTICHE).write_text(json.dumps(grezzi), encoding="utf-8")
    letto, avviso = statistiche.carica(avvio=False)
    assert avviso is None
    assert letto.dati["conti"]["tiri"] == 0
    assert letto.dati["conti"]["centri"] == 3
    assert letto.dati["tempo_di_gioco"] == 0.0 and letto.dati["somme"]["punteggi"] == 0
    assert "punteggio" not in letto.dati["primati"]
    assert letto.dati["suoni"] == {"colpito": 2}
    assert letto.dati["mira"]["alzo"]["minimo"] == 0 and letto.dati["mira"]["alzo"]["classi"] == [0] * statistiche.CLASSI
    assert letto.dati["forme"]["seno"]["apparsi"] == 0
    assert letto.dati["ultime"][0]["punteggio"] == 0
    # La pagina si compone senza sollevare, e un tiro con numeri enormi non entra nei conti.
    assert letto.righe()
    letto.tiro((enorme, 0.5, 0.5), esito(precisione=enorme, punti=enorme, distanza_dal_vicino=enorme, serie=enorme))
    assert letto.dati["conti"]["punti"] == 0 and "serie" not in letto.dati["primati"]


def test_file_e_copia_rovinati_ripartono_da_zero(cartella_di_prova):
    file = cartella_di_prova / costanti.FILE_STATISTICHE
    file.write_text(json.dumps("non un dizionario"), encoding="utf-8")
    (cartella_di_prova / (costanti.FILE_STATISTICHE + ".bak")).write_text("rotta", encoding="utf-8")
    letto, avviso = statistiche.carica()
    assert letto.dati["conti"]["avvii"] == 1
    assert letto.dati["conti"]["tiri"] == 0
    assert "non contiene le statistiche" in avviso and "Riparto da zero" in avviso


def test_completa_risana_i_tipi_sbagliati():
    grezzi = {
        "dal": "non una data",
        "conti": {"tiri": 5, "centri": -1, "avvii": "tre", "chiave_futura": 4, "falso": True},
        "tempo_di_gioco": "molto",
        "somme": [],
        "mira": {"alzo": {"minimo": 2, "classi": [1, 2]}, "direzione": "rotta"},
        "forme": {"seno": {"apparsi": 3, "colpiti": "x"}, "nuova": {"apparsi": 1}},
        "moto": {"fermi": None},
        "primati": {"punteggio": {"valore": 10, "quando": "2026-11-18T10:00:00"}, "rotto": {"valore": 1, "quando": "ieri"}},
        "ultime": [{"quando": "2026-11-18T10:00:00", "punteggio": 10, "motivo": "boh"}, {"quando": "no"}, 3],
        "suoni": {"sparo": 2.0, "rotto": "x"},
    }
    dati = statistiche.completa(grezzi, "2026-11-19T18:03:00")
    assert dati["dal"] == "2026-11-19T18:03:00"
    assert dati["conti"]["tiri"] == 5 and dati["conti"]["centri"] == 0 and dati["conti"]["avvii"] == 0
    assert dati["conti"]["chiave_futura"] == 4 and "falso" not in dati["conti"]
    assert dati["tempo_di_gioco"] == 0.0
    assert dati["mira"]["alzo"]["minimo"] == 2 and dati["mira"]["alzo"]["classi"] == [0] * statistiche.CLASSI
    assert dati["mira"]["direzione"]["minimo"] == 0
    assert dati["forme"]["seno"] == {"apparsi": 3, "colpiti": 0}
    assert dati["forme"]["nuova"] == {"apparsi": 1, "colpiti": 0}
    assert list(dati["primati"]) == ["punteggio"]
    assert len(dati["ultime"]) == 1 and dati["ultime"][0]["motivo"] == "riserva_vuota"
    assert dati["suoni"] == {"sparo": 2}
    assert statistiche.completa("rotto", "2026-11-19T18:03:00")["conti"]["tiri"] == 0


def test_righe_vuote():
    righe = nuove().righe()
    assert righe[0] == f"Statistiche di Ciechino {costanti.VERSIONE}, raccolte da giovedì 19 novembre 2026: 1 giorno, oggi compreso."
    assert righe[1].startswith("Le sezioni: 1 In breve; 2 Le partite;")
    titoli = [r for r in righe if r.startswith("Sezione ")]
    assert titoli[0] == "Sezione 1 di 8, in breve."
    assert len(titoli) == 8
    assert "Ancora niente da dire." in righe


def test_righe_piene():
    orologio = Orologio()
    s = statistiche.Statistiche(ora=orologio)
    s.conta("avvii")
    s.conta("partite_iniziate", 2)
    s.conta("mire_avviate", 3)
    s.conta("caratteristica_nuova", 4)
    s.bersaglio_apparso("seno", False, False)
    s.bersaglio_apparso("sega_inversa", True, True)
    s.mira("direzione", 0.55)
    s.mira("alzo", 0.0)
    s.mira("potenza", 1.0)
    s.mira_sparata(8.2, 5)
    s.tiro((0.55, 0.0, 1.0), esito(precisione=0.64, punti=12340, distanza_dal_vicino=0.05, serie=1))
    s.tiro((0.2, 0.2, 0.2), esito(colpito=False, distanza_dal_vicino=3.2))
    s.suono("sparo")
    s.suono("sparo")
    s.suono("colpito")
    orologio.quando = datetime(2026, 11, 21, 9, 5)
    s.partita_finita({"punteggio": 12340, "livello": 1, "tiri": 2, "centri": 1, "durata_s": 192.0, "motivo": "abbandonata"})
    righe = s.righe(nomi_dei_suoni={"sparo": "lo sparo del cannone"})
    testo = "\n".join(righe)
    assert righe[0].endswith("raccolte da giovedì 19 novembre 2026: 3 giorni, oggi compreso.")
    assert "Sezione 9 di 9, gli altri conti." in righe
    assert "Caratteristica nuova: 4." in righe
    assert "Centri: 1, 50% dei tiri." in righe
    assert "Precisione media dei centri: 64%." in righe
    assert "Punti fatti: 12.340." in righe
    assert "Partite abbandonate: 1." in righe
    assert "Partite iniziate e non concluse, perché sono in corso o il programma si è chiuso: 1." in righe
    assert "Durata media di una partita: 3 minuti e 12 secondi." in righe
    assert "Direzione, valori presi: 1." in righe
    # Dalla 2.0.0 i valori sono quelli della mira manuale (D29), e quelli rimasti a un capo della scala hanno la loro riga.
    assert "Direzione, scelti con la mira manuale: 1, 100%." in righe
    assert "Alzo, scelti con la mira manuale: 1, 100%." in righe and "Alzo, lasciati a un capo della scala: 1, 100% dei manuali." in righe
    assert "Potenza, lasciati a un capo della scala: 1, 100% dei manuali." in righe
    assert not any(r.startswith("Direzione, lasciati") for r in righe) and "scivolat" not in testo and "nei bip" not in testo
    assert "Mire finite col colpo: 1." in righe and "Tempo medio di una mira: 8 secondi." in righe
    assert "Tasti premuti nella mira: 5, in media 5,0 a mira." in righe
    assert "Direzione, valore medio: 55% della scala." in righe
    assert "Direzione, valori per fasce della scala: da 50 a 60%: 1." in righe
    assert "Bersagli mobili: 1 apparso, 0 colpiti, 0%." in righe
    assert "Forma dente di sega inverso: 1 apparso, 0 colpiti, 0%." in righe
    assert "Forma seno: 1 apparso, 1 colpito, 100%." in righe
    assert "Punteggio più alto in una partita: 12.340 punti, sabato 21 novembre 2026." in righe
    assert "Il tiro passato più vicino al centro di un bersaglio: 0,05 metri dal centro, giovedì 19 novembre 2026." in righe
    assert "Il tiro a vuoto passato più vicino al centro di un bersaglio: 3,20 metri dal centro, giovedì 19 novembre 2026." in righe
    assert "Sabato 21 novembre 2026 alle 9:05: 12.340 punti, livello 1, 1 centro su 2 tiri, 3 minuti e 12 secondi, abbandonata." in righe
    assert "Eventi sonori in tutto: 3." in righe
    assert "Lo sparo del cannone: 2." in righe
    assert "Colpito: 1." in righe
    # Niente righe vuote, niente separatori grafici, nessun segnaposto rimasto.
    assert all(r.strip() for r in righe)
    assert not re.search(r"[-_=]{3,}", testo)
    assert "{" not in testo and "}" not in testo


def test_contatori_della_finestra_e_delle_pause_con_la_loro_etichetta():
    s = nuove()
    s.conta("avvii")
    s.conta("lingua_cambiata")
    s.conta("mail_al_pub_pronte", 3)
    s.conta("registri_al_pub", 2)
    s.conta("ingressi_in_classifica", 4)
    s.conta("pause", 5)
    s.conta("pause_automatiche", 6)
    s.conta("proiettile_cambiato", 7)
    s.conta("partite_col_seno", 8)
    s.conta("partite_col_triangolo", 9)
    s.conta("partite_con_la_sega_morbida", 10)
    s.conta("scheda_cambiata", 11)
    s.conta("scheda_non_aperta", 12)
    s.conta("pause_rifiutate", 13)
    s.conta("attese_della_palestra", 14)
    s.conta("ascolti_aperti", 15)
    s.conta("ascolti_d_avvio", 16)
    s.conta("passi_ascoltati", 17)
    s.conta("ascolti_finiti", 18)
    righe = s.righe()
    # Gli Ascolti (D23), in breve, dopo le schede audio e prima delle mail al PUB, nell'ordine.
    ascolti = ["Aperture degli Ascolti: 15.", "Ascolti aperti da soli all'avvio, prima della prima partita: 16.", "Passi degli Ascolti ascoltati: 17.",
               "Ascolti seguiti fino all'ultimo passo: 18."]
    primo = righe.index(ascolti[0])
    assert righe[primo:primo + 4] == ascolti and righe[primo - 1] == "Schede audio scelte che non si sono aperte: 12." and righe[primo + 4] == "Mail al PUB preparate: 3."
    for riga in ("Cambi di lingua: 1.", "Mail al PUB preparate: 3.", "Mail d'aiuto al PUB coi registri allegati: 2.", "Partite entrate in classifica: 4.",
                 "Pause chieste con Ctrl+P: 5.", "Pause automatiche, per un dialogo o un menu aperto o un'altra finestra: 6.", "Cambi della forma del proiettile: 7.",
                 "Partite col proiettile in seno: 8.", "Partite col proiettile in triangolo: 9.", "Partite col proiettile in sega morbida: 10.",
                 "Cambi della scheda audio: 11.", "Schede audio scelte che non si sono aperte: 12.",
                 "Pause rifiutate, chieste con Ctrl+P fuori dalla palestra: 13.", "Attese della palestra dopo un tiro: 14."):
        assert riga in righe
    # D22: le due voci della palestra stanno con le pause, il rifiuto subito dopo quelle chieste, le attese dopo quelle automatiche.
    assert righe.index("Pause rifiutate, chieste con Ctrl+P fuori dalla palestra: 13.") == righe.index("Pause chieste con Ctrl+P: 5.") + 1
    assert righe.index("Attese della palestra dopo un tiro: 14.") == righe.index("Pause automatiche, per un dialogo o un menu aperto o un'altra finestra: 6.") + 1
    # Il cambio del proiettile sta in breve, subito dopo quello della lingua (D17), e dopo di lui le due voci della scheda audio (D20).
    assert righe.index("Cambi della forma del proiettile: 7.") == righe.index("Cambi di lingua: 1.") + 1
    assert righe.index("Cambi della scheda audio: 11.") == righe.index("Cambi della forma del proiettile: 7.") + 1
    assert righe.index("Schede audio scelte che non si sono aperte: 12.") == righe.index("Cambi della scheda audio: 11.") + 1
    # Nessuno di loro finisce negli altri conti, che restano per le chiavi nuove.
    assert not any("altri conti" in r for r in righe)
    assert [r for r in righe if r.startswith("Sezione ")][-1] == "Sezione 8 di 8, i suoni."


def test_la_mira_manuale_e_quella_di_d25_con_le_loro_etichette():
    """D29 e D25: nei tiri, dopo le mire avviate, le mire finite col colpo, quelle scadute, il tempo medio di una mira e i tasti
    premuti, poi le mire annullate con Esc; in fondo le barre ripartite senza lo spazio e i proiettili perduti, i conti delle
    scivolate che la 2.0.0 non accresce più, detti «prima della 2.0.0»."""
    s = nuove()
    s.conta("mire_avviate", 9)
    s.mira_sparata(12.5, 4)
    s.mira_sparata(30.0, 3, scaduta=True)
    s.mira_sparata(None, 2.6)
    s.mira_sparata(-1.0, -2)
    s.conta("mire_scadute")
    s.conta("mire_annullate", 2)
    s.conta("barre_ripartite", 7)
    s.conta("proiettili_perduti", 1)
    righe = s.righe()
    mire = righe.index("Mire avviate: 9.")
    # Il tempo medio è la somma dei secondi, 42,5, sulle quattro mire; i tasti sono dieci, 2,5 a mira.
    assert righe[mire + 1:mire + 8] == ["Mire finite col colpo: 4.", "Mire scadute, col colpo partito da solo allo scadere del tempo: 1.",
                                        "Tempo medio di una mira: 11 secondi.", "Tasti premuti nella mira: 10, in media 2,5 a mira.",
                                        "Mire annullate con Esc: 2.", "Barre della mira ripartite da capo senza lo spazio, prima della 2.0.0: 7.",
                                        "Proiettili perduti, con una barra mai fermata dallo spazio, prima della 2.0.0: 1."]
    assert not any("altri conti" in r for r in righe)
    # Senza mire sparate il tempo medio e i tasti tacciono, e i conti vecchi a zero non si dicono.
    vuote = nuove()
    vuote.conta("mire_avviate", 1)
    righe = vuote.righe()
    assert righe[righe.index("Mire avviate: 1.") + 1].startswith("Sezione ")
    assert not any(r.startswith(("Tempo medio di una mira", "Tasti premuti", "Barre della mira", "Proiettili perduti")) for r in righe)


def test_la_precisione_globale(cartella_di_prova):
    """D26: la precisione globale di ogni tiro dà la media dei tiri e il primato della migliore; quella media di ogni partita va fra
    le ultime partite, dà la media per partita e il suo primato, dalla 0.11.8 soltanto con almeno TIRI_PER_IL_PRIMATO_DELLA_MEDIA
    tiri, che fino alla 1.0.0 erano COLPI_INIZIALI: D30 ha alzato la riserva iniziale, e il primato vale ancora dalle partite di
    almeno 10 tiri. Un tiro o una partita senza, come le partite di prima di D26, non contano nelle medie, e i dati di prima si
    leggono."""
    minimo = costanti.TIRI_PER_IL_PRIMATO_DELLA_MEDIA
    orologio = Orologio()
    s = statistiche.Statistiche(ora=orologio)
    assert s.tiro((0.5, 0.5, 0.5), esito(precisione_globale=0.95)) == []
    assert s.tiro((0.1, 0.1, 0.1), esito(colpito=False, distanza_dal_vicino=9.0, precisione_globale=0.8)) == []
    assert s.tiro((0.5, 0.5, 0.5), esito(precisione=0.6, precisione_globale=0.975, distanza_dal_vicino=0.4)) == ["precisione", "vicino", "precisione_globale"]
    assert s.tiro((0.2, 0.2, 0.2), esito(colpito=False, distanza_dal_vicino=None, precisione_globale=None)) == []
    somme = s.dati["somme"]
    assert somme["tiri_col_globale"] == 3 and abs(somme["precisione_globale"] - 2.725) < 1e-9
    assert s.dati["primati"]["precisione_globale"]["valore"] == 0.975
    assert s.partita_finita({"punteggio": 300, "livello": 1, "tiri": 14, "centri": 2, "durata_s": 60.0, "motivo": "abbandonata",
                             "precisione_globale": 0.90833333}) == []
    # Una partita di TIRI_PER_IL_PRIMATO_DELLA_MEDIA tiri prende il primato; con i numeri di D30 ne ha meno dei COLPI_INIZIALI.
    assert s.partita_finita({"punteggio": 100, "livello": 1, "tiri": minimo, "centri": 1, "durata_s": 10.0, "motivo": "riserva_vuota",
                             "precisione_globale": 0.95}) == ["precisione_globale_media"]
    # Dalla 0.11.8 una partita più corta entra nelle medie e nelle ultime partite, ma non prende il primato.
    assert s.partita_finita({"punteggio": 50, "livello": 1, "tiri": minimo - 1, "centri": 0, "durata_s": 30.0, "motivo": "abbandonata",
                             "precisione_globale": 0.99}) == []
    s.partita_finita({"punteggio": 0, "livello": 1, "tiri": 1, "centri": 0, "durata_s": 5.0, "motivo": "riserva_vuota", "precisione_globale": None})
    s.partita_finita({"punteggio": 0, "livello": 1, "tiri": 1, "centri": 0, "durata_s": 5.0, "motivo": "riserva_vuota", "precisione_globale": 1.7})
    assert [p["precisione_globale"] for p in s.dati["ultime"]] == [0.9083, 0.95, 0.99, None, None]
    assert somme["partite_col_globale"] == 3 and abs(somme["globale_delle_partite"] - 2.8483) < 1e-9
    assert s.dati["primati"]["precisione_globale_media"]["valore"] == 0.95
    righe = s.righe()
    assert "Precisione globale media dei tiri: 90,8%." in righe
    assert "Precisione globale media per partita: 94,9%." in righe
    assert "La precisione globale migliore in un tiro: 97,5%, giovedì 19 novembre 2026." in righe
    assert "La precisione globale media migliore in una partita: 95,0%, giovedì 19 novembre 2026." in righe
    assert (f"Giovedì 19 novembre 2026 alle 18:03: 100 punti, livello 1, 1 centro su {minimo} tiri, precisione globale media 95,0%, 10 secondi, "
            "finita a riserva vuota.") in righe
    assert (f"Giovedì 19 novembre 2026 alle 18:03: 50 punti, livello 1, 0 centri su {minimo - 1} tiri, precisione globale media 99,0%, 30 secondi, "
            "abbandonata.") in righe
    assert "Giovedì 19 novembre 2026 alle 18:03: 0 punti, livello 1, 0 centri su 1 tiro, 5 secondi, finita a riserva vuota." in righe
    # I file di prima di D26, senza le somme nuove e senza la precisione delle ultime partite, si leggono da zero.
    grezzi = json.loads(json.dumps(s.dati))
    for chiave in ("precisione_globale", "tiri_col_globale", "globale_delle_partite", "partite_col_globale"):
        del grezzi["somme"][chiave]
    for partita in grezzi["ultime"]:
        del partita["precisione_globale"]
    letto = statistiche.Statistiche(dati=grezzi, ora=orologio)
    assert letto.dati["somme"]["tiri_col_globale"] == 0 and all(p["precisione_globale"] is None for p in letto.dati["ultime"])
    assert letto.righe()


def test_il_proiettile_perduto_nella_media_come_zero():
    """Dalla 0.11.8, per scelta di Gabriele del 20 novembre 2026, il proiettile perduto di D25 entra nella media della precisione
    globale dei tiri come 0%, ma non fa il primato: nemmeno quando è il primo tiro della storia, che lo farebbe nascere a zero.
    Dalla 2.0.0 la partita non ha più proiettili perduti (D29), ma Statistiche.tiro tiene ancora la regola, e la prova resta con lei."""
    s = nuove()
    perduto = esito(colpito=False, forma=None, distanza_dal_vicino=None, serie=0, precisione_globale=0.0, perduto=True)
    assert s.tiro([], perduto) == []
    somme = s.dati["somme"]
    assert (somme["tiri_col_globale"], somme["precisione_globale"]) == (1, 0.0) and "precisione_globale" not in s.dati["primati"]
    assert s.dati["conti"]["tiri_a_vuoto"] == 1
    # Il primo tiro vero dà il primo valore del primato, che non si annuncia; il perduto che segue non lo tocca.
    assert s.tiro((0.5, 0.5, 0.5), esito(precisione_globale=0.9)) == []
    assert s.tiro([], perduto) == []
    assert s.dati["primati"]["precisione_globale"]["valore"] == 0.9 and somme["tiri_col_globale"] == 3
    assert "Precisione globale media dei tiri: 30,0%." in s.righe()


def test_i_conti_delle_scivolate_prima_della_2_0_0():
    """Un file della 1.0.0 ha i valori presi con le scivolate: scelti con lo spazio, fermati al minimo nei bip, presi al massimo
    con lo spazio appena finita la scivolata, e quelli di prima della 0.10.0, quando la scivolata arrivata in fondo senza lo spazio
    valeva il massimo (D3). Dalla 2.0.0 si leggono senza perdere niente, accanto ai valori della mira manuale (D29), e le etichette
    dicono che sono di prima della 2.0.0; i valori presi li contano tutti, e quelli lasciati a un capo si contano sui manuali."""
    vecchio = statistiche.nuovi_dati("2026-11-19T18:03:00")
    for parametro in costanti.PARAMETRI:
        for chiave in ("manuali", "ai_capi"):
            del vecchio["mira"][parametro][chiave]
    vecchio["mira"]["alzo"].update({"scelto": 8, "minimo": 2, "massimo_con_lo_spazio": 2, "massimo": 4})
    s = statistiche.Statistiche(dati=json.loads(json.dumps(vecchio)), ora=Orologio())
    alzo = s.dati["mira"]["alzo"]
    assert (alzo["manuali"], alzo["ai_capi"], alzo["scelto"], alzo["minimo"], alzo["massimo_con_lo_spazio"], alzo["massimo"]) == (0, 0, 8, 2, 2, 4)
    for valore in (1.0, 0.5, 0.25, 0.65):
        s.mira("alzo", valore)
    assert (alzo["manuali"], alzo["ai_capi"], alzo["scelto"], alzo["minimo"], alzo["massimo_con_lo_spazio"], alzo["massimo"]) == (4, 1, 8, 2, 2, 4)
    righe = s.righe()
    presi = [r for r in righe if r.startswith("Alzo, ")]
    assert presi == ["Alzo, valori presi: 20.", "Alzo, scelti con la mira manuale: 4, 20%.",
                     "Alzo, scelti con lo spazio nella scivolata, prima della 2.0.0: 8, 40%.", "Alzo, fermati al minimo nei bip, prima della 2.0.0: 2, 10%.",
                     "Alzo, presi al massimo con lo spazio appena finita la scivolata, prima della 2.0.0: 2, 10%.",
                     "Alzo, scivolate arrivate in fondo senza lo spazio, prese al massimo prima della 0.10.0: 4, 20%.",
                     "Alzo, lasciati a un capo della scala: 1, 25% dei manuali.", "Alzo, valore medio: 60% della scala.",
                     "Alzo, valori per fasce della scala: da 20 a 30%: 1; da 50 a 60%: 1; da 60 a 70%: 1; da 90 a 100%: 1."]
    # La direzione e la potenza, che non hanno valori, tacciono.
    assert not any(r.startswith(("Direzione, ", "Potenza, ")) for r in righe)
    # Il file riscritto e riletto tiene tutte le chiavi.
    riletto = statistiche.Statistiche(dati=json.loads(json.dumps(s.dati)), ora=Orologio()).dati["mira"]["alzo"]
    assert (riletto["manuali"], riletto["ai_capi"], riletto["scelto"], riletto["minimo"], riletto["massimo_con_lo_spazio"], riletto["massimo"]) == (4, 1, 8, 2, 2, 4)


def test_ogni_chiave_dei_conti_ha_la_sua_riga():
    s = nuove()
    for chiave in statistiche.CHIAVI_DEI_CONTI:
        s.conta(chiave, 3)
    righe = s.righe()
    assert not any("altri conti" in r for r in righe)


def _chiavi_contate(percorso):
    """Le chiavi scritte per esteso nelle chiamate a conta e _conta di un modulo: ogni testo nel
    primo argomento, anche dentro un'espressione come «"a" if x else "b"»."""
    albero = ast.parse(percorso.read_text(encoding="utf-8"))
    chiavi = set()
    for nodo in ast.walk(albero):
        if not isinstance(nodo, ast.Call) or not nodo.args:
            continue
        funzione = nodo.func
        nome = funzione.attr if isinstance(funzione, ast.Attribute) else getattr(funzione, "id", None)
        if nome not in ("conta", "_conta"):
            continue
        chiavi.update(c.value for c in ast.walk(nodo.args[0]) if isinstance(c, ast.Constant) and isinstance(c.value, str))
    return chiavi


def test_ogni_chiave_contata_dalla_partita_e_dalla_finestra_ha_un_etichetta():
    radice = Path(statistiche.__file__).resolve().parent
    contate = _chiavi_contate(radice / "partita.py") | _chiavi_contate(radice / "gui" / "finestra.py") | _chiavi_contate(radice / "ascolti.py")
    # La prova deve trovare davvero le chiamate: se non ne trova, il modo di contare è cambiato.
    assert {"partite_iniziate", "ingressi_in_classifica", "proiettile_cambiato", "scheda_cambiata", "scheda_non_aperta"} <= contate
    # Gli Ascolti (D23): la finestra conta le aperture, quelle dell'avvio e quelli finiti, la regia i passi.
    assert {"ascolti_aperti", "ascolti_d_avvio", "ascolti_finiti", "passi_ascoltati"} <= contate
    # La mira manuale (D29): la partita conta le mire scadute; le sparate e i loro tasti li conta mira_sparata.
    assert "mire_scadute" in contate and {"mire_sparate", "mire_scadute", "tasti_della_mira"} <= set(statistiche.CHIAVI_DEI_CONTI)
    assert contate - set(statistiche.CHIAVI_DEI_CONTI) == set()


def test_i_conti_delle_partite_per_forma_del_proiettile_hanno_un_etichetta():
    """La partita conta le partite di ogni forma del proiettile con una chiave presa da CONTI_DEL_PROIETTILE: la prova
    con ast non la vede scritta per esteso, e la guarda qui (D17)."""
    import partita

    assert set(partita.CONTI_DEL_PROIETTILE) == set(costanti.PROIETTILE_FORME)
    assert set(partita.CONTI_DEL_PROIETTILE.values()) <= set(statistiche.CHIAVI_DEI_CONTI)


# L'azzeramento (D37) e i conti della classifica che si scambia (D38).

def test_l_azzeramento_riparte_da_zero_e_conta_se_stesso():
    orologio = Orologio()
    s = statistiche.Statistiche(ora=orologio)
    for chiave in ("partite_iniziate", "tiri", "classifiche_esportate"):
        s.conta(chiave, 5)
    orologio.quando = datetime(2026, 12, 14, 22, 0)
    s.azzera()
    assert s.dati["dal"] == "2026-12-14T22:00:00"
    assert s.dati["conti"]["azzeramenti"] == 1
    assert all(valore == 0 for chiave, valore in s.dati["conti"].items() if chiave != "azzeramenti")
    s.azzera()
    assert s.dati["conti"]["azzeramenti"] == 2
    righe = s.righe(oggi=datetime(2026, 12, 14, 22, 0))
    assert "Azzeramenti delle statistiche: 2." in righe


def test_i_conti_della_classifica_che_si_scambia_hanno_le_loro_righe():
    s = nuove()
    etichette = {"classifiche_esportate": "Classifiche esportate: 1.", "mail_della_classifica": "Mail con la classifica allegata preparate: 1.",
                 "classifiche_importate": "Classifiche importate: 1.", "voci_importate": "Voci entrate in classifica importando: 1.",
                 "importazioni_rifiutate": "File di classifica rifiutati: 1."}
    for chiave in etichette:
        assert chiave in statistiche.CHIAVI_DEI_CONTI
        s.conta(chiave)
    righe = s.righe(oggi=datetime(2026, 11, 19, 18, 3))
    assert all(riga in righe for riga in etichette.values())
