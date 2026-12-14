"""
Ciechino, la mail con un allegato attraverso il MAPI semplice di Windows (D38).
Autori: Gabriele Battaglia (IZ4APU) & ClaudIA (Claude Opus 5.5, UltraCode).
Nasce il 2026-12-14 con la 2.5.0, per la mail che porta la classifica esportata. mailto, che usano
le mail del PUB, gli allegati non li porta; il MAPI semplice sì, con MAPISendMailW e MAPI_DIALOG:
il programma di posta che Windows registra per il MAPI, come Thunderbird o l'Outlook classico, apre
una mail nuova con oggetto, testo e allegato, e chi gioca sceglie il destinatario e la spedisce. Il
nuovo Outlook di Windows 11 il MAPI non lo ha: lì, e dove il MAPI fallisce, la finestra torna
finestra_mail di GBwx, col percorso del file negli appunti.
programma_mapi dice il programma registrato, senza aprire niente: senza un programma registrato
MAPISendMailW non si chiama, perché Windows mostrerebbe un suo messaggio d'errore. prepara blocca
finché il programma di posta non restituisce il controllo, che l'Outlook classico fa a mail spedita o
chiusa: si chiama da un filo a parte, che inizializza COM a sé.
"""

import ctypes
import os
import sys

# I codici del MAPI che contano qui: la mail presa dal programma di posta, e quella chiusa senza spedirla.
SUCCESSO = 0
ANNULLATA = 1
# Il codice di prepara quando il MAPI non c'è o non si chiama.
NON_DISPONIBILE = -1
MAPI_LOGON_UI = 0x1
MAPI_DIALOG = 0x8
# L'allegato non sta in un punto del testo.
SENZA_POSIZIONE = 0xFFFFFFFF
COINIT_APARTMENTTHREADED = 0x2


def programma_mapi():
    """Il nome del programma di posta che Windows usa per il MAPI semplice, dalla chiave Clients\\Mail
    dell'utente e poi da quella del computer, come Mozilla Thunderbird; None se non ce n'è uno, e fuori da Windows."""
    if sys.platform != "win32":
        return None
    import winreg

    for radice in (winreg.HKEY_CURRENT_USER, winreg.HKEY_LOCAL_MACHINE):
        try:
            with winreg.OpenKey(radice, r"Software\Clients\Mail") as chiave:
                nome, _tipo = winreg.QueryValueEx(chiave, "")
        except OSError:
            continue
        if isinstance(nome, str) and nome.strip():
            return nome.strip()
    return None


class _Destinatario(ctypes.Structure):
    _fields_ = [("ulReserved", ctypes.c_ulong), ("ulRecipClass", ctypes.c_ulong), ("lpszName", ctypes.c_wchar_p),
                ("lpszAddress", ctypes.c_wchar_p), ("ulEIDSize", ctypes.c_ulong), ("lpEntryID", ctypes.c_void_p)]


class _Allegato(ctypes.Structure):
    _fields_ = [("ulReserved", ctypes.c_ulong), ("flFlags", ctypes.c_ulong), ("nPosition", ctypes.c_ulong),
                ("lpszPathName", ctypes.c_wchar_p), ("lpszFileName", ctypes.c_wchar_p), ("lpFileType", ctypes.c_void_p)]


class _Messaggio(ctypes.Structure):
    _fields_ = [("ulReserved", ctypes.c_ulong), ("lpszSubject", ctypes.c_wchar_p), ("lpszNoteText", ctypes.c_wchar_p),
                ("lpszMessageType", ctypes.c_wchar_p), ("lpszDateReceived", ctypes.c_wchar_p), ("lpszConversationID", ctypes.c_wchar_p),
                ("flFlags", ctypes.c_ulong), ("lpOriginator", ctypes.POINTER(_Destinatario)), ("nRecipCount", ctypes.c_ulong),
                ("lpRecips", ctypes.POINTER(_Destinatario)), ("nFileCount", ctypes.c_ulong), ("lpFiles", ctypes.POINTER(_Allegato))]


def prepara(oggetto, corpo, allegato):
    """
    Apre nel programma di posta del MAPI una mail nuova, senza destinatario, con oggetto, testo e il
    file allegato, da completare e spedire: restituisce il codice del MAPI, SUCCESSO, ANNULLATA o un
    errore, o NON_DISPONIBILE se il MAPI non c'è. Blocca finché il programma di posta non restituisce
    il controllo: si chiama da un filo a parte. Non spedisce niente: spedisce chi gioca.
    """
    if sys.platform != "win32":
        return NON_DISPONIBILE
    try:
        funzione = ctypes.WinDLL("mapi32").MAPISendMailW
    except (OSError, AttributeError):
        return NON_DISPONIBILE
    funzione.argtypes = [ctypes.c_size_t, ctypes.c_size_t, ctypes.POINTER(_Messaggio), ctypes.c_ulong, ctypes.c_ulong]
    funzione.restype = ctypes.c_ulong
    file = _Allegato(0, 0, SENZA_POSIZIONE, os.path.abspath(allegato), os.path.basename(allegato), None)
    messaggio = _Messaggio(0, oggetto, corpo.replace("\n", "\r\n"), None, None, None, 0, None, 0, None, 1, ctypes.pointer(file))
    ole32 = ctypes.WinDLL("ole32")
    inizializzato = ole32.CoInitializeEx(None, COINIT_APARTMENTTHREADED) in (0, 1)
    try:
        return int(funzione(0, 0, ctypes.byref(messaggio), MAPI_LOGON_UI | MAPI_DIALOG, 0))
    except OSError:
        return NON_DISPONIBILE
    finally:
        if inizializzato:
            ole32.CoUninitialize()
