# Analisi frodi bancarie

Progetto di analisi dati focalizzato sulla sicurezza informatica. Il sistema simula l'attività di un analista che deve identificare pattern comuni nelle frodi per migliorare le strategie di prevenzione del management.

Il software è stato sviluppato a **dicembre 2025** come esercitazione pratica per l'esame di laboratorio di programmazione.

## Il dataset
Il dataset analizzato è il [transactions data bank fraud detection](https://www.kaggle.com/datasets/qusaybtoush1990/transactions-data-bank-fraud-detection) e contiene oltre 1 milione di record. 
Per ogni transazione sono presenti dati come:
* Data, importo e ID dell'account
* Saldo prima e dopo la transazione
* Città, tipologia di carta e scopo del pagamento
* Genere dell'utente e indicatore di frode (is_fraud)

## Pulizia dei dati
Il dataset originale presentava diverse criticità risolte tramite la funzione `puliziaDataset`:
1. **Nomi colonne**: rinominati per essere più intuitivi (es. `oldbalanceOrg` diventa `OLD_BALANCE`).
2. **Formato date**: conversione delle stringhe (es. 26-May-13) in oggetti datetime.
3. **Normalizzazione città**: rimosso il suffisso ", India" che si ripeteva in ogni record.
4. **Valori booleani**: conversione dei valori numerici 0/1 in True/False per la colonna delle frodi.
5. **Genere**: trasformazione delle lettere M/F in Male/Female.

## Analisi e grafici
L'analisi si è concentrata esclusivamente sulle transazioni illecite per estrarre dati utili tramite la libreria Matplotlib.

Sono state effettuate 6 analisi principali:
1. **Modalità**: frequenza di truffa per tipologia di transazione per capire i metodi prediletti dai truffatori.
2. **Carta utilizzata**: confronto tra i tipi di carta per individuare quelle più vulnerabili.
3. **Vittime**: distribuzione delle truffe tra maschi e femmine tramite grafico a torta.
4. **Categorie**: analisi degli ambiti di spesa in cui avvengono più frodi.
5. **Città**: calcolo del denaro totale rubato per città (top 15).
6. **Periodi**: studio della stagionalità delle truffe su base mensile.

## Struttura del codice
* `Main.py`: punto di ingresso del programma.
* `bank.py`: contiene la logica di pulizia e i filtri applicati al dataset.
* `Costanti.py`: gestione delle stringhe e dei parametri fissi.

## Tecnologie
* Python
* Pandas (manipolazione dati)
* Matplotlib (visualizzazione dati)