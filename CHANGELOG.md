# Changelog - Ciechino

Tutti i cambiamenti e le novità introdotte nelle versioni di Ciechino.

## [2.5.5] - 2026-12-15

Il README aggiorna il catalogo delle traduzioni con pybabel update --ignore-obsolete: le frasi che Ciechino non usa più non restano nei messages.po come voci obsolete. Oggi i cataloghi non ne hanno, e il programma non cambia (richiesta di Gabriele del 15 dicembre 2026, nata dalla pulizia dei cataloghi di Orologic e di Tornello).

## [2.5.4] - 2026-12-15

La distanza si sente meglio (D40): il volume scende di mezzo decibel a metro, il doppio di prima. Un bersaglio sulla sfera vicina, a 30 metri, suona come prima, e uno sulla sfera lontana, a 80, è 25 decibel più piano invece di 12,5: i vicini restano forti e i lontanissimi suonano lontanissimi. La stessa legge vale per il proiettile, il tonfo, il colpito e il bonus colpito, così un effetto e un bersaglio alla stessa distanza tornano insieme. Il proiettile appena sparato, nei primi 15 metri, non supera il volume di prima, e oltre i 123 metri il volume non scende più. Scelta da Gabriele con una prova d'ascolto alla cieca, quattro preferenze su quattro per la legge nuova e nessuna nelle coppie di controllo.

Pubblicata su GitHub il 15 dicembre 2026 come release v2.5.4, con l'archivio Ciechino.zip e l'installatore Ciechino-Setup.exe in allegato. Verificato che l'aggiornamento automatico la riconosca e ne riceva le note. L'eseguibile è stato provato su una copia a volume zero, su un desktop di Windows nascosto: apertura, gli Ascolti partiti da soli alla prima apertura, chiusura senza processi rimasti e senza auto_updater_error.log.

## [2.5.3] - 2026-12-15

Le classifiche esportate, i file «Ciechino top 100» che Esporta la classifica scrive accanto ai dati, restano fuori dall'archivio dell'aggiornamento e dall'installatore, come la classifica, le statistiche e le impostazioni: sono di chi gioca, e un pacchetto preparato dopo una partita di prova non deve portarsele dietro.

Pubblicata su GitHub il 15 dicembre 2026 come release v2.5.3, dopo le prove di Gabriele, con l'archivio Ciechino.zip e l'installatore Ciechino-Setup.exe in allegato. È la prima release dopo la 2.0.3, e porta anche le novità dalla 2.1.0 alla 2.5.2, che non sono uscite da sole. Verificato che l'aggiornamento automatico la riconosca e ne riceva le note. L'eseguibile è stato provato su una copia a volume zero, su un desktop di Windows nascosto: apertura, gli Ascolti partiti da soli alla prima apertura, la collezione dei suoni nel pacchetto, chiusura senza processi rimasti e senza auto_updater_error.log.

## [2.5.2] - 2026-12-14

Quando parte il colpo, con Invio o allo scadere del tempo della mira, la vista scrive una riga sola, il numero del tiro e i tre valori come li diceva la barra di stato, per esempio «Tiro 12: direzione 12,5 gradi a sinistra, alzo 45,0 gradi, potenza 63%.», e il cursore ci va sopra prima che il fuoco torni alla vista. Così NVDA legge quella riga, e non più il resoconto lungo del tiro di prima, che stava sotto il cursore. La riga resta l'ultima della vista finché il proiettile non tocca terra o un bersaglio; poi arriva il resoconto del tiro, come prima. La sintesi non la ripete.

## [2.5.1] - 2026-12-14

Le tre voci nuove del menu Partita hanno ciascuna il suo suono, scelto da Gabriele all'ascolto. Esporta la classifica suona la classifica che parte, come una busta spedita: tre note che salgono e vanno dal centro verso destra, poi una scivolata in alto, tutta a destra. Importa una classifica suona il suo rovescio, la classifica di un altro che arriva da sinistra e si posa al centro, quando le sue voci si fondono con la tua. Azzera le statistiche suona il contatore che torna a zero, il rovescio del suono delle statistiche: tocchi svelti che scendono da destra a sinistra e una nota grave che si ferma al centro, dopo il sì alla domanda. I suoni sono adesso 86 in tutto, in 11 gruppi.

## [2.5.0] - 2026-12-14

La classifica si scambia, come ha chiesto Gabriele: due voci nuove nel menu Partita. Esporta la classifica scrive tutta la classifica in un file accanto ai dati di Ciechino, col nome Ciechino top 100 e la data, per esempio Ciechino top 100 2026-12-14.ciechino; il file è cifrato e sigillato, così nessuno lo legge con un altro programma, e se qualcuno lo modifica, anche di un solo carattere, Ciechino lo rifiuta. Poi prepara una mail con l'oggetto Ciechino top 100, il destinatario vuoto e il file già allegato, nel programma di posta che Windows usa per gli allegati, come Thunderbird o l'Outlook classico: il destinatario lo scegli tu, e la spedisci tu. Senza un programma così, come col nuovo Outlook, si apre la finestra della mail del PUB, col percorso del file negli appunti da incollare nella finestra Allega.

Importa una classifica apre il dialogo di Windows per scegliere il file ricevuto. Se il sigillo è intatto, le sue voci si fondono con la tua classifica, sempre nei cento posti: quelle che c'erano già, anche le tue tornate indietro dal file di un altro, non entrano due volte, e quelle che non ci stanno restano fuori. Nella classifica la posizione di una voce importata è fra parentesi quadre, come [10]. Un resoconto dice quante voci sono entrate, quante c'erano già, quante sono rimaste fuori e quante delle tue sono uscite per far loro posto. Le statistiche contano le classifiche esportate, le mail preparate, le classifiche importate, le voci entrate e i file rifiutati.

## [2.4.0] - 2026-12-14

Azzera le statistiche, nel menu Partita: dopo una domanda, col No già scelto, conti, primati e ultime partite ripartono da zero, e il numero delle partite da 1; la classifica resta com'è. Una partita in corso si abbandona prima. Le statistiche contano gli azzeramenti, l'unico conto che un azzeramento non cancella, e dopo un azzeramento gli Ascolti non si riaprono da soli all'avvio.

## [2.3.0] - 2026-12-14

Ogni partita ha il suo numero, come ha chiesto Gabriele, e la classifica lo scrive fra parentesi tonde accanto al nome: Gabry (1) è la prima partita giocata, e se la seconda la gioca Ginny, lei avrà il (2). Il numero conta tutte le partite cominciate, anche quelle abbandonate o rimaste fuori dalla classifica, e riparte da 1 soltanto quando si azzerano le statistiche; parte dal conto delle partite iniziate che le statistiche avevano già. Lo dice anche l'annuncio della voce nuova. Le voci entrate prima non hanno il numero.

## [2.2.1] - 2026-12-14

Il colpo parte sempre dal centro, come ha chiesto Gabriele: fino alla 2.2.0 il proiettile si sentiva subito nel punto del puntatore, perché la panoramica di ogni suono è l'angolo da cui lo senti stando sul cannone, e la parabola del proiettile, che parte proprio dal cannone, quell'angolo non lo cambia mai. Adesso il proiettile parte dal centro, come lo sparo, e si sposta verso il lato del tiro in linea retta, coi metri che percorre: a metà strada è a metà, e quando arriva, sul bersaglio o a terra, è esattamente nel punto dell'impatto, quello della direzione. La parabola, cioè la nota che sale e scende con l'altezza, e il volume che cala con la distanza non cambiano. Anche negli Ascolti e nell'esempio della scelta del proiettile.

## [2.2.0] - 2026-12-14

La potenza ha il suo motore, come ha chiesto Gabriele: per tutta la mira la nota del puntatore salta su e giù di 45 hertz, come il battito di un motore, più lento con la potenza bassa e più svelto con quella alta, da 2 a 52 volte al secondo, 27 a metà, da dove parte la mira. Mentre muovi la potenza con Home e Fine, la nota non è quella dell'alzo ma resta a 450 hertz, così senti soltanto il motore e il volume; quando lasci il tasto torna la nota dell'alzo. Il volume segue la potenza come prima, e la direzione, l'alzo, le tacche e i capi non cambiano. I numeri li ha scelti Gabriele all'ascolto. Anche negli Ascolti, nel passo della mira, il puntatore ha il suo motore.

I livelli e i primati suonano adesso i trofei di PokerMachine, i premi più belli della collezione dei suoni, scelti da Gabriele all'ascolto. Ogni livello raggiunto ha il suo, dal secondo al quattordicesimo, sempre più grande salendo, e dal quattordicesimo in su suona l'ultimo; fino alla 2.1.0 tutti i livelli avevano lo stesso suono. Ogni primato battuto ha il suo trofeo, più grande per i primati più difficili da battere, dalla partita più lunga fino al punteggio più alto; quando un tiro, o la fine della partita, ne batte più d'uno, i trofei suonano tutti, in fila, dal più facile al più difficile. Nella partita abbandonata il resoconto dice i primati battuti, ma i trofei non suonano. I suoni sono adesso 83 in tutto, in 11 gruppi.

## [2.1.0] - 2026-11-24

L'installatore si chiama Ciechino-Setup.exe, senza il numero della versione, chiesto da Gabriele il 2 dicembre 2026: il link all'ultima release resta lo stesso a ogni versione.

Dopo ogni tiro il resoconto dice la situazione, come ha chiesto Gabriele: due righe nuove, subito dopo il sommario, o in testa al resoconto dal settimo livello, dove il sommario non c'è. La prima dice il livello: quanti colpi hai sparato nel livello, quanti ne restano nella riserva, quanti bersagli hai preso nel livello e quanti ne mancano per passare al seguente, per esempio Sparati 4 colpi nel livello, 18 in riserva; presi 2 bersagli, ne mancano 8 al livello 2. Col centro che chiude il livello dice livello superato. La seconda dice il tempo di gioco fin lì, senza le pause e le attese della palestra, come la colonna Tempo della classifica, e il posto che avresti in classifica coi punti di quel momento, con il nome, i punti e il distacco di chi ti sta davanti, per esempio Tempo 03:25; in classifica 4°, dietro Gabry, 1.570 punti, distacco 340. A pari punti resta davanti chi c'era prima, come in classifica. Al primo posto dice il vantaggio su chi segue; finché la partita resta fuori, perché non ha ancora punti o non supera la centesima voce, dice fuori classifica, con l'ultima voce e il distacco.

Anche l'annuncio per la sintesi dice il posto, subito dopo l'esito: per esempio A vuoto, riserva 18. 4°, a 340, e poi il sommario come prima; al primo posto 1°, più 330.

## [2.0.3] - 2026-11-22

Il puntatore della mira prende adesso il timbro del tuo proiettile, quello che scegli con Proiettile nel menu Impostazioni, il seno se non l'hai cambiato. Nella 2.0.1 era in onda triangolare, il timbro di molti bersagli: muovendo l'alzo vicino alla nota di un bersaglio in triangolo, l'orecchio poteva fondere i due suoni e sentire il puntatore da un punto sbagliato, come ha notato Gabriele. Il timbro del proiettile nessun bersaglio lo usa, e puntatore e proiettile non suonano mai insieme.

Durante la mira, dallo spazio fino al colpo, il puntatore non tace più coi valori fermi: resta acceso 18 decibel più piano, col volume che segue sempre la potenza, così sai sempre dove stai puntando. Tace allo sparo, con Esc e durante la pausa, e si riaccende alla ripresa. Negli Ascolti, fra le due corse di ogni valore, il puntatore resta acceso piano come in partita.

Pubblicata su GitHub il 22 novembre 2026 come release v2.0.3, dopo il collaudo di Gabriele, con l'archivio Ciechino.zip e l'installatore Ciechino-Setup-2.0.3.exe in allegato. È la prima release dopo la 1.0.0, e porta anche le novità della 2.0.0 e della 2.0.1, che non sono uscite da sole. Verificato che l'aggiornamento automatico la riconosca e ne riceva le note. L'eseguibile è stato provato su una copia a volume zero, su un desktop di Windows nascosto: apertura sulla scheda audio, gli Ascolti partiti da soli alla prima apertura coi loro quattordici passi, la collezione dei suoni nel pacchetto, chiusura senza processi rimasti e senza auto_updater_error.log.

## [2.0.1] - 2026-11-22

Il suono della mira adesso è il tuo puntatore, come ha chiesto Gabriele: una voce sola, in onda triangolare, che porta sempre tutti e tre i valori, la direzione nel punto da cui arriva, l'alzo nell'altezza della nota, da 150 a 2.400 hertz, e la potenza nel volume. Se muovi la direzione, la nota e il volume restano quelli dell'alzo e della potenza, e lo stesso per gli altri due; con due tasti giù cambiano insieme due cose dello stesso suono. Fino alla 2.0.0 ogni valore aveva la sua voce, e gli altri due tacevano.

La potenza va adesso da meno 29 a meno 9 decibel, 20 decibel dal minimo al massimo invece di 40, così il puntatore si sente bene anche con la potenza al minimo. Le tacche dei decimi e il colpo sordo dei capi arrivano dal punto del puntatore, con la direzione di quell'istante. Negli Ascolti il passo della mira fa sentire il puntatore, con un valore alla volta e gli altri due al centro.

## [2.0.0] - 2026-11-22

Lo spazio dei bersagli non è più un cubo, ma una cupola, come ha voluto Gabriele: un guscio fra due sfere centrate sotto i tuoi piedi, la vicina di 30 metri di raggio e la lontana di 80, che si apre davanti a te da 40 gradi a sinistra a 40 gradi a destra e sale dal prato fino a 78,8 metri d'altezza. Ne resta fuori soltanto un cono stretto in cima, sopra gli 80 gradi d'elevazione, dove arriverebbe soltanto un tiro quasi verticale. Le scale della mira sono adesso tutte utili: la direzione copre esattamente i due lati della cupola, l'alzo va da 15 a 85 gradi, e la potenza arriva sempre a 39,6 metri al secondo, mentre il suo minimo segue l'alzo, 17,7 metri al secondo a 45 gradi e 28,0 a 15, così ogni combinazione dei tre valori attraversa la cupola e nessun pezzo delle scale spara dove un bersaglio non può stare. Ogni punto della cupola si raggiunge coi tre valori dentro le loro scale, capi compresi: con la mira manuale un capo si tocca tenendo giù il tasto, e il margine del 2% che teneva lontani i capi non serve più. I bersagli mobili rimbalzano sulle pareti della cupola, e il bonus la attraversa da un lato all'altro.

La nota del proiettile non resta più ferma in cima ai tiri alti: sale di un'ottava ogni 20,25 metri, quattro ottave fino a 81 metri, appena sopra l'apice del tiro più alto, che arriva a 80,4, così il suono sale e scende per tutto il volo. Al suolo resta il La a 220 hertz, e la panoramica è tutta da un lato sui lati della cupola, vicini o lontani. Anche la precisione globale si misura nella cupola: la retta va dal centro del bersaglio al punto della cupola più lontano da lui, lunga 63,9 metri per un bersaglio nel mezzo della cupola e 109,3 per uno in un angolo in fondo, e un tiro passato a 10 metri dal centro del bersaglio vale l'84,3% nel primo caso e il 90,8% nel secondo.

Al posto delle tre scivolate c'è la mira manuale. La barra spaziatrice avvia la mira, coi tre valori al centro della loro scala, e ognuno si muove finché tieni giù il suo tasto: le frecce sinistra e destra la direzione, le frecce su e giù l'alzo, Home e Fine la potenza, anche due valori insieme, da un capo all'altro della scala in 3 secondi. Mentre si muove, un valore suona con la voce della sua scivolata di prima, ha una tacca a ogni decimo che attraversa, nei due versi, da 1.200 a 2.400 hertz, e ai capi si ferma col suo suono, un doppio colpo sordo. Invio spara; Esc annulla il tiro, e il proiettile resta nella riserva. Durante la mira il cursore va sul controllo Mira, che non è un testo, così NVDA lascia passare le frecce, Home e Fine come pressioni vere, e dopo il colpo torna nella vista. I tasti dei valori muovono la mira soltanto col cursore sulla Mira: F5 e F7 lo portano nella vista o nella barra, per leggere, e lì le frecce, Home e Fine fanno quello che fanno sempre, mentre Invio ed Esc valgono anche da lì; F6, col suo suono, lo riporta sulla Mira. Intanto la barra di stato, che adesso ha cinque righe, dice i tre valori, in gradi, sempre con un decimale, e in percentuale, e i secondi che restano. Escono i bip, il silenzio fra le barre, le barre che ricominciano e il proiettile perduto col suo suono, e lo scatto del valore preso diventa il suono dei capi; F6 ha il suo, un tocco doppio fra quelli di F5 e di F7: i suoni sono adesso 60 in tutto, in 10 gruppi.

Nella palestra, i primi tre livelli, la mira non ha tempo; dal quarto livello ne ha 30 secondi, uno in meno a ogni livello, fino a 10 dal ventiquattresimo in poi, con un tick a ogni secondo sempre più acuto, e allo scadere il colpo parte da solo, coi valori di quel momento. Il tempo della mira parte dopo gli avvisi e il resoconto del tiro di prima, come il suono del livello superato, così i tick non li coprono, e fino a lì i secondi restano tutti. Durante la mira il tempo del gioco non si ferma più: i bersagli cantano al volume pieno, perché tu possa giudicare la loro distanza, e i mobili e il bonus continuano a muoversi, quindi si mira dove saranno quando arriva il proiettile.

La riserva è più larga: si parte con 20 colpi, ogni livello chiuso ne dà 15 e un centro sul bonus 8, al posto di 10, 10 e 5. Il primato della precisione globale media vale ancora per le partite di almeno dieci tiri.

Gli Ascolti sono rifatti per la cupola e per la mira manuale: il bersaglio gira da un lato all'altro della cupola, scende a terra e sale lungo la sua volta, viene vicino e va lontano, e il passo della mira fa correre ogni valore come coi suoi tasti, con le tacche e il suono dei capi. C'è un passo nuovo, Il tempo della mira, coi tick dei 10 secondi della mira più breve e lo sparo che parte da solo, e i passi sono adesso quattordici.

Le statistiche contano le mire finite col colpo, quelle scadute, col colpo partito da solo, il tempo medio di una mira e i tasti premuti nella mira, in tutto e in media a mira; per la direzione, l'alzo e la potenza, i valori scelti con la mira manuale e quelli lasciati a un capo della scala. I conti delle scivolate, delle barre ripartite e dei proiettili perduti delle versioni di prima restano, con l'etichetta che dice che vengono da prima della 2.0.0.

## [1.0.0] - 2026-11-20

La prima versione pubblica di Ciechino, il tiro a segno a orecchio. Davanti a te, in un cubo di 50 metri per lato, cantano i bersagli: la panoramica dice dove stanno a destra o a sinistra, la nota quanto sono in alto, il volume quanto sono lontani. Scegli direzione, alzo e potenza fermando con la barra spaziatrice tre suoni che scivolano, poi segui il colpo con l'orecchio. I primi tre livelli sono la palestra, dove dopo ogni tiro la partita aspetta che tu abbia capito; gli Ascolti, nel menu Aiuto, insegnano a sentire lo spazio prima di giocare, e alla prima apertura partono da soli. I cento punteggi migliori restano nella classifica, una griglia da leggere in braille, e le statistiche contano tutto, primati compresi.

Rispetto alla 0.12.0, l'ultima provata prima della pubblicazione, il gioco non cambia: dalla cartella strumenti sono usciti i banchi d'ascolto con cui Gabriele ha tarato le scivolate, i bersagli e il proiettile, perché le loro scelte sono ormai tutte dentro Ciechino.

Pubblicata su GitHub il 20 novembre 2026 come release v1.0.0, con l'archivio Ciechino.zip e l'installatore Ciechino-Setup-1.0.0.exe in allegato. Verificato che l'aggiornamento automatico la riconosca e ne riceva le note. L'eseguibile è stato provato su una copia a volume zero, su un desktop di Windows nascosto: apertura sulla scheda audio, gli Ascolti partiti da soli alla prima apertura, la collezione dei suoni nel pacchetto, chiusura senza processi rimasti e senza auto_updater_error.log.

## [0.12.0] - 2026-11-20

La classifica è più ricca, come voleva Gabriele: ogni voce dice, oltre alla posizione, al nome e al punteggio, il livello raggiunto, i tiri sparati, i centri, bonus compresi, la precisione globale media della partita, i tiri a vuoto compresi, il tempo di gioco, senza le pause e senza le attese della palestra, e quanti giorni fa è stata fatta. Ed è una griglia allineata: dopo la riga che dice quante voci ci sono, una riga coi titoli delle colonne, poi una voce per riga, coi campi in colonna, da leggere in braille scorrendo su e giù. Il tempo si scrive come un cronometro, 12:05, e dall'ora in su 01:02:05; la voce appena entrata finisce con la parola nuova. Nella finestra di Ctrl+K la griglia ha un carattere a larghezza fissa, così resta in colonna anche sullo schermo.

Le voci entrate in classifica prima di questa versione non hanno la precisione, che allora non si salvava: restano dove sono, e nella sua colonna dicono n.d. Con la lettura dei resoconti accesa, la sintesi dice la voce nuova a parole, con tutti i suoi campi.

## [0.11.10] - 2026-11-20

La precisione globale ha una misura nuova, voluta da Gabriele nel terzo collaudo: non più la diagonale del cubo, ma la retta che va dal centro del bersaglio al punto più lontano del cubo, il suo angolo più lontano, da confrontare con la distanza a cui il proiettile è passato dal centro. Per un bersaglio nel centro del cubo quella retta è lunga 43,3 metri, per uno in un angolo 86,6: un tiro passato a 10 metri dal centro del bersaglio vale il 76,9% nel primo caso e l'88,5% nel secondo, e uno passato a 47 metri, che prima valeva ancora il 45,6%, vale lo 0% nel centro del cubo e il 45,7% in un angolo. Un centro al primo livello vale sempre più dell'88,2%. Le precisioni globali già scritte nelle statistiche restano quelle della misura di prima, e un primato nato allora può essere più alto di quanto la misura nuova darebbe allo stesso tiro.

La voce Ascolti sta soltanto nel menu Aiuto, con la sua lettera a: quella del menu Impostazioni, che la doppiava, non c'è più.

## [0.11.8] - 2026-11-20

La riga del sommario coi numeri non ha più lo spazio dopo i due punti, come L:+2,5 V:+7,7 P:+12,1 I:-23,2 G:91,4%: così i valori e la precisione globale stanno tutti nei primi 40 caratteri, e la legenda comincia dal quarantunesimo. Dal quarto al sesto livello le parole hanno la loro riga, e la precisione globale col punto di vista va sempre sulla riga sotto.

Lo spazio premuto appena finita una scivolata prende il massimo per tre decimi di secondo, non più 50 millesimi; dopo, la barra ricomincia. Corretto anche un difetto nascosto, che con la compensazione del tasto poteva far ricominciare la barra proprio a chi aveva preso il massimo.

Nelle statistiche il proiettile perduto entra nella precisione globale media come un tiro allo 0%, il primato della media migliore in una partita vale soltanto per le partite di almeno dieci tiri, e i massimi presi con lo spazio hanno una voce loro, separata da quella delle versioni prima della 0.10.0, che contava le scivolate arrivate in fondo senza lo spazio.

## [0.11.0] - 2026-11-20

Arriva la precisione globale, chiesta da Gabriele: ogni resoconto, tranne quello del proiettile perduto, che non ha volo, dice quanto il proiettile si è avvicinato al bersaglio considerando l'intero cubo, in percentuale con un decimale. Si misura dal centro del bersaglio, colpito o passato più vicino, sulla diagonale del cubo, 86,6 metri: un centro al primo livello vale sempre più del 94%, e la precisione di prima, quella che raddoppia i punti, resta com'è. Nei primi tre livelli sta nel sommario coi numeri, come G, nei tre seguenti accanto alle parole, e dopo nella riga dell'esito; la voce e il braille la dicono sempre.

Le statistiche contano la precisione globale media dei tiri e quella per partita, le ultime partite dicono la loro media, e due primati nuovi, la precisione globale migliore in un tiro e la media migliore in una partita, si annunciano quando li batti.

## [0.10.0] - 2026-11-20

Le barre della mira aspettano la barra spaziatrice: quella che arriva in fondo senza che tu la fermi non vale più il massimo, ma ricomincia da capo, col suo secondo di silenzio e i suoi bip. Ogni barra suona al più cinque volte; se anche la quinta passa senza spazio, il colpo non parte e il proiettile è perduto, come un tiro a vuoto, con un suono suo, la miccia che si spegne, e il suo resoconto. Lo spazio premuto appena finita la scivolata vale ancora il massimo.

Durante la mira Esc annulla il tiro: il proiettile resta nella riserva, i bersagli tornano a cantare, e c'è un suono anche per questo, il respiro che si lascia andare. La barra di stato lo ricorda, e dal secondo giro di una barra dice quale giro suona; la guida F1 lo dice. I suoni sono adesso 60 in tutto, in 10 gruppi, e le statistiche contano le mire annullate, le barre ripartite e i proiettili perduti.

## [0.9.2] - 2026-11-20

La riga del sommario si legge meglio sul display braille: comincia coi numeri, ciascuno con la sua iniziale, come L: +1,9 V: +15,8 P: +24,7 I: -18,5, tutti nei primi 40 caratteri, e dal quarantunesimo una legenda breve dice che cosa vuol dire ogni lettera. Una misura che non c'è si dice con la sua lettera e la parola manca, e la legenda spiega perché. Nei livelli delle parole le parole vengono prima, e la legenda dopo. La voce e il braille dicono l'esito e i numeri, senza la legenda.

## [0.9.1] - 2026-11-20

Il resoconto del tiro arriva un secondo dopo la fine del suono dell'impatto, come ha chiesto Gabriele: il jingle o il tonfo si sentono per intero, e poi un attimo di silenzio prima della voce.

## [0.9.0] - 2026-11-20

Arrivano gli Ascolti, il tutorial audio chiesto da Gabriele: nel menu Impostazioni e nel menu Aiuto, una finestra racconta un passo alla volta come suona lo spazio di Ciechino, e la barra spaziatrice fa sentire il passo, quante volte vuoi, Invio passa al seguente, Esc chiude. Si comincia col test stereo, che ti dice se cuffie o altoparlanti sono nel verso giusto; poi un bersaglio al centro del cubo va a sinistra e a destra, scende a terra e sale al soffitto, viene vicino al massimo e va lontano al massimo, e salta in tre punti a caso, che dopo l'ascolto il testo ti dice in metri, così controlli l'orecchio.

Seguono un bersaglio che cresce da piccolissimo a gigantesco, le dodici forme dell'oscillazione e i timbri dei bersagli, ognuno col suo nome, le tre scivolate della mira come in partita, il proiettile in volo dallo sparo al tonfo, il jingle del centro e quello del bonus, vicino e lontano, e un bonus che attraversa il cubo. Il passo del vicino e del lontano serve anche a ritarare l'orecchio sulla distanza quando cambi il volume del computer o le cuffie.

Finché non hai giocato la prima partita, Ciechino apre gli Ascolti da solo all'avvio, la sala briefing dei suoni di Gabriele, dopo i suoni dell'apertura e prima della proposta di un aggiornamento. L'apertura degli Ascolti ha il suo suono, e i suoni sono adesso 58 in tutto, in 10 gruppi; le statistiche contano le aperture degli Ascolti, quelle all'avvio, i passi ascoltati e gli Ascolti seguiti fino in fondo.

## [0.8.0] - 2026-11-20

Ciechino non è ancora pubblicato: la prima versione pubblica sarà la 1.0.0, e fino ad allora il numero sale a ogni novità e a ogni correzione. La 0.8.0 raccoglie il gioco nato il 19 novembre 2026 e le sette novità venute dai banchi d'ascolto e dal primo collaudo di Gabriele: i suoni del colpo, la forma del proiettile, i bersagli sempre diversi, la mira ritoccata, la scelta della scheda audio, il sommario del tiro e la palestra. Questo blocco racconta il gioco intero, com'è oggi, per chi lo prova per la prima volta. Il nome è un gioco di parole fra cieco e cecchino, e l'idea è di Gabriele, che voleva un gioco di mira in cui l'orecchio facesse tutto il lavoro degli occhi.

Davanti a te, a 30 metri, comincia un cubo di 50 metri per lato, e là dentro cantano i bersagli: ognuno con una voce che vibra attorno alla sua nota, in una di dodici forme, dal seno all'onda quadra, dal dente di sega al trillo, e con il timbro, i dettagli della forma e l'ampiezza dell'oscillazione presi un poco a caso, così due bersagli non suonano mai proprio uguali. Il lato si sente nella panoramica, l'altezza nella nota, da 220 hertz al suolo con un'ottava ogni 16,7 metri circa, la distanza nel volume. La grandezza di un bersaglio si sente nell'ampiezza della sua oscillazione: più è largo il vibrato, più è grande il bersaglio.

Per sparare si avvia la mira con la barra spaziatrice: il tempo si ferma, i bersagli restano dove sono, più piano, e tre scivolate scelgono la direzione, l'alzo e la potenza. Ognuna comincia dopo un secondo di silenzio con tre bip, poi scivola per tre secondi, con dieci tacche che ne contano i decimi, e la barra spaziatrice la ferma nel punto esatto che senti, senza gradini. Poi parte il colpo, e lo segui con l'orecchio mentre sale, si allontana e ricade, fino all'impatto o fino al tonfo a terra, ciascuno dal punto in cui avviene. Il proiettile canta in seno, oppure nella forma d'onda che scegli con Proiettile, nel menu Impostazioni, fra seno, triangolo e sega morbida, sentendo un esempio di ciascuna; vale dalla partita seguente, e i bersagli non la usano mai, così il colpo non si confonde con loro. Tutte le misure sono vere: metri, gradi e metri al secondo.

I colpi sono una riserva: si parte con 10, un tiro a vuoto ne costa uno, un centro non costa niente e vale fino al doppio se lo prendi nel cuore. Dieci centri chiudono il livello e danno altri 10 colpi. Salendo, i bersagli si rimpiccioliscono fino a mezzo metro, dal quarto livello si muovono e rimbalzano sulle pareti del cubo, dall'ottavo diventano due, poi tre e quattro, e dal terzo può attraversare il cubo un bersaglio bonus, che vale cinque volte un bersaglio normale del suo livello e regala cinque colpi.

Dopo ogni tiro, quando il suono dell'impatto è finito, arriva il resoconto, che comincia con un sommario: dice dal bersaglio, colpito o mancato, di quanto il proiettile è passato a destra o a sinistra del suo centro, e quanto sopra o sotto, quando arriva alla sua distanza, se lì saliva o scendeva, e di quanto è lungo o corto quando, scendendo, ripassa alla sua altezza: le misure di un artigliere, col segno che dice la correzione. Fino al terzo livello il sommario dà i numeri, in metri e in gradi col segno, fino al sesto soltanto le parole, come a destra, sopra, lungo, in discesa, poi tace; la voce e il braille lo leggono subito dopo l'esito. Poi il resoconto dice l'esito, i valori del colpo, quanto è salito, quanto è andato lontano e di quanto si è spostato di lato; dopo un centro, anche dove stava il bersaglio; nei primi tre livelli, dopo un tiro a vuoto, di quanto e dove hai mancato il bersaglio, a destra o a sinistra, sopra o sotto, lungo o corto. Il resoconto arriva nella vista della partita e, se vuoi, da solo alla voce e al braille del tuo screen reader.

I primi tre livelli sono una palestra: dopo ogni tiro la partita si ferma e tace, per leggere il resoconto con calma, e la barra spaziatrice chiama il bersaglio nuovo dopo un centro, o riporta all'ascolto dopo un tiro a vuoto; il tempo delle attese non conta nella durata della partita. Nella palestra Ctrl+P mette in pausa la partita, anche a metà della mira, e la fa riprendere; dal quarto livello si torna subito ad ascoltare, e la pausa con Ctrl+P non c'è più. La partita si ferma da sola, in silenzio e in tutti i livelli, anche quando apri un menu o una finestra di dialogo o passi a un'altra applicazione, e riprende da sola quando torni. Ctrl+N e l'uscita, con una partita in corso, chiedono prima se abbandonarla.

La scheda audio la sceglie Ciechino da solo, quella di Windows nel modo più pronto, oppure tu, con Scheda audio, nel menu Impostazioni, o con Ctrl+Maiusc+X: l'elenco comprende anche le cuffie Bluetooth accese dopo l'avvio, dice la latenza di ogni scheda e avvisa delle interfacce che possono zittire NVDA, con la via per tornare a orecchio alla scelta automatica, e del vivavoce delle cuffie, che suona come un telefono. La scheda scelta vale da subito, anche a partita in corso, e resta per i prossimi avvii; se non c'è, Ciechino suona su quella automatica e lo dice, senza dimenticare la tua scelta.

La classifica tiene i cento punteggi migliori, con il nome, che si chiede soltanto a chi ci entra, e l'età del record in giorni. Le statistiche contano tutto: le partite, i tiri, i valori presi con ogni scivolata, i bersagli forma per forma e timbro per timbro, i bonus, le pause, i suoni, le ultime dieci partite e i primati, dal punteggio più alto alla serie di centri più lunga, che il resoconto annuncia quando li batti.

Ogni azione ha il suo suono, 57 in tutto, in 10 gruppi, e due azioni non ne condividono mai uno: gli effetti del tiro sono di rumore, lunghi e marcati, bianco lo sparo, grave, rosa il centro, azzurro il bonus, marrone il tonfo a terra, e il centro e il bonus finiscono ciascuno col suo jingle, tre note il primo, otto più acute e brillanti il secondo. Nel menu Aiuto ci sono la guida ai comandi, il manuale, le novità, le informazioni, l'offerta di un caffè e le due voci del PUB, il gruppo di supporto. Ciechino si aggiorna da solo, si apre una volta sola, e annota gli errori imprevisti, anche quelli del motore audio, in un registro accanto al programma, da allegare quando chiedi aiuto; se la scheda audio smette di rispondere, lo dice e continua senza suono, finché Ctrl+Maiusc+X non ridà il suono.

## [0.1.0] - 2026-11-19

La nascita di Ciechino, il tiro a segno a orecchio, dal punto 73 di idee.txt di Gabriele: il gioco di base, la finestra, il motore audio, la classifica e le statistiche.
