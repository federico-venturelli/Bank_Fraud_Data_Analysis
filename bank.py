import time
import pandas as pd
import matplotlib.pyplot as plt
import Costanti as C
from colorama import init

#chiama le funzioni che eseguono operazioni di lettura, pulizia, scrittura nuovo dataset e analisi
def main() -> None:
    init(autoreset=True)
    bankDs = letturaCsv()
    puliziaDataset(bankDs)
    scritturaCsv(bankDs)
    analisiDataset(bankDs)

#legge il file csv
def letturaCsv() -> pd.DataFrame:
    print(C.MESSAGGIO_LETTURA_FILE)
    bankDs = pd.read_csv(C.filepath)
    return bankDs

#pulisce il dataset
def puliziaDataset(bankDs: pd.DataFrame) -> None:
    bankDs.rename(columns={"Date": "DATE",
                           "nameOrig": "ID_TRANSACTION",
                           "amount": "AMOUNT",
                           "oldbalanceOrg": "OLD_BALANCE",
                           "newbalanceOrig": "NEW_BALANCE",
                           "City": "INDIAN_CITIES",
                           "type": "TRANSACTION_TYPE",
                           "Card Type": "CARD_TYPE",
                           "Exp Type": "TRANSACTION_PURPOSE",
                           "Gender": "GENDER",
                           "isFraud": "IS_FRAUD"
                           }, inplace=True)

    bankDs["IS_FRAUD"] = bankDs.loc[:,"IS_FRAUD"].astype(bool)
    bankDs["GENDER"] = bankDs.loc[:,"GENDER"].replace({"F": "Female", "M": "Male"})
    bankDs["DATE"] = pd.to_datetime(bankDs.loc[:,"DATE"], format="%d-%b-%y")
    bankDs["INDIAN_CITIES"] = bankDs.loc[:,"INDIAN_CITIES"].str.replace(", India", "")

#crea il nuovo file csv pulito
def scritturaCsv(bankDs: pd.DataFrame) -> None:
    bankDs.to_csv(C.filepathDestinazione, index=False)

#funzione che attende che l'utente prema invio per continuare, così da "stoppare" l'esecuzione e non stampare tutto insieme
def invioPerContinuare() -> None:
    print(C.MESSAGGIO_INVIO_PER_CONTINUARE)
    opzioneSelezionata = None
    while opzioneSelezionata is None:
        opzioneSelezionata = input().strip()
        if opzioneSelezionata == "":
            break
        else:
            print(C.MESSAGGIO_ERRORE_INVIO_PER_CONTINUARE)
            opzioneSelezionata = None

#simula il tempo
def timer() -> None:
    time.sleep(0.5)

#simula il tempo dell'analisi
def avvioAnalisi() -> None:
    print(C.MESSAGGIO_AVVIO_ANALISI, end="")
    timer()
    print(C.PUNTO_AVVISO, end="")
    timer()
    print(C.PUNTO_AVVISO, end="")
    timer()
    print(C.PUNTO_AVVISO + "\n")
    timer()

#analizza e stampa grafici relativi alle truffe
def analisiDataset(bankDs: pd.DataFrame) -> None:
    totaleTransazioni = len(bankDs)
    banksFrodiDs = bankDs.loc[bankDs.loc[:,"IS_FRAUD"] == True].copy()
    totaleFrodi = len(banksFrodiDs)
    totaleSoldiRubati = banksFrodiDs.loc[:,"AMOUNT"].sum()

    print(C.COLORE_TITOLO + "\nHAI EFFETTUATO L'ACCESSO AL SISTEMA DI SICUREZZA DELLA BANCA")
    avvioAnalisi()
    print(f"Analisi completata su {totaleTransazioni:,} transazioni")
    print(f"Rilevate {totaleFrodi:,} truffe per un totale di {totaleSoldiRubati:,.2f} ₹ rupie indiane")

    invioPerContinuare()

    print(C.COLORE_TITOLO_SECONDARIO + "In che modo vengono rubati i soldi?")
    avvioAnalisi()
    contoTipi = banksFrodiDs.loc[:, "TRANSACTION_TYPE"].value_counts()
    plt.figure(figsize=(10, 8))
    barre = plt.bar(contoTipi.index, contoTipi.values, width=0.7, color="#2b91c4")
    plt.grid(axis="y", linestyle="--")
    plt.title("Frodi in base alla tipologia della transazione", fontsize=20, weight="bold", pad=10, color="#2b91c4")
    plt.xlabel("TIPO TRANSAZIONE", weight="bold", color="#333333")
    plt.ylabel("NUMERO FRODI", weight="bold", color="#333333")
    for bar in barre:
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 1000,
            f"{bar.get_height():,}",
            horizontalalignment="center",
            color="#2b91c4",
            weight="bold"
        )
    plt.show()
    tipiMax = contoTipi.idxmax()
    print("Il metodo più colpito da truffe è: " + tipiMax)

    invioPerContinuare()

    print(C.COLORE_TITOLO_SECONDARIO + "Quale carta è più soggetta a furti?")
    avvioAnalisi()
    contoCarte = banksFrodiDs.loc[:, "CARD_TYPE"].value_counts()
    plt.figure(figsize=(10, 6))
    barre = plt.bar(contoCarte.index, contoCarte.values, width=0.6, color="#2b91c4")
    plt.grid(axis="y", linestyle="dotted")
    plt.title("Frodi in base alla carta utilizzata nella transazione", fontsize=20, weight="bold", pad=10, color="#2b91c4")
    plt.xlabel("CARTA UTILIZZATA", weight="bold", color="#333333")
    plt.ylabel("NUMERO FRODI", weight="bold", color="#333333")
    for bar in barre:
        altezza = bar.get_height()
        somma = contoCarte.sum()
        percentuale = altezza / somma * 100
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 500,
            f"{percentuale:.1f}%",
            horizontalalignment="center",
            color="#2b91c4",
            weight="bold"
        )
    plt.show()
    cartaMax = contoCarte.idxmax()
    print("La carta più colpita da truffe è: " + cartaMax)

    invioPerContinuare()

    print(C.COLORE_TITOLO_SECONDARIO + "Chi è la vittima?")
    avvioAnalisi()
    contoGenere = banksFrodiDs.loc[:, "GENDER"].value_counts()
    plt.figure(figsize=(8, 6))
    plt.pie(contoGenere.values, labels=contoGenere.index, autopct="%.1f%%", colors=["#dc143c", "#00508b"], startangle=90, explode=[0.05, 0], shadow=True)
    plt.title("Frodi per genere", fontsize=20, pad=10, weight="bold", color="#2b91c4")
    plt.show()
    genereMax = contoGenere.idxmax()
    print("Il genere più colpito da truffe è: " + genereMax)

    invioPerContinuare()

    print(C.COLORE_TITOLO_SECONDARIO + "In che categoria di acquisto si nascondono le truffe?")
    avvioAnalisi()
    contoScopo = banksFrodiDs.loc[:, "TRANSACTION_PURPOSE"].value_counts()
    plt.figure(figsize=(12, 6))
    barre = contoScopo.iloc[::-1].plot(kind="barh", color="#2b91c4", width=0.8)
    plt.title("Categorie transazioni nelle truffe", fontsize=20, weight="bold", pad=10, color="#2b91c4")
    plt.xlabel("NUMERO FRODI", weight="bold", color="#333333")
    plt.ylabel("CATEGORIA", weight="bold", color="#333333")
    plt.grid(axis="x", linestyle="--")
    for bar in barre.patches:
        plt.text(
            bar.get_width() + 1500,
            bar.get_y() + bar.get_height() / 2,
            f"{bar.get_width():,}",
            horizontalalignment="center",
            color="#2b91c4",
            weight="bold"
        )
    plt.show()
    categoriaMax = contoScopo.idxmax()
    print("La categoria più colpita da truffe è: " + categoriaMax)

    invioPerContinuare()

    print(C.COLORE_TITOLO_SECONDARIO + "In che città avvengono le truffe più grandi?")
    avvioAnalisi()
    sommaPerCitta = banksFrodiDs.groupby("INDIAN_CITIES")["AMOUNT"].sum().sort_values(ascending=False).head(15) / 1000000
    plt.figure(figsize=(14, 8))
    barre = sommaPerCitta.iloc[::-1].plot(kind="barh", color="#2b91c4", width=0.8)
    plt.title("Top 15 città in cui avvengono le truffe più grandi", fontsize=20, weight="bold", pad=10, color="#2b91c4")
    plt.xlabel("TOTALE DENARO RUBATO (in milioni)", weight="bold", color="#333333")
    plt.ylabel("CITTA'", weight="bold", color="#333333")
    plt.grid(axis="x", linestyle="--")
    for bar in barre.patches:
        altezza = bar.get_width()
        percentuale = altezza / (banksFrodiDs["AMOUNT"].sum() / 1000000) * 100
        plt.text(
            bar.get_width() + 15,
            bar.get_y() + bar.get_height() / 2,
            f"{percentuale:.1f}%",
            horizontalalignment="center",
            color="#2b91c4",
            weight="bold"
        )
    plt.show()
    cittaMax = sommaPerCitta.idxmax()
    print(f"La città con più soldi rubati è: {cittaMax} con un totale di {sommaPerCitta.max():,.2f} ₹ milioni di rupie rubate")

    invioPerContinuare()

    print(C.COLORE_TITOLO_SECONDARIO + "In che periodo avvengono le truffe?")
    avvioAnalisi()
    banksFrodiDs["mese_numero"] = banksFrodiDs.loc[:, "DATE"].dt.month
    trendMesi = banksFrodiDs.loc[:, "mese_numero"].value_counts().sort_index()
    nomiMesi = ["Jan", "Feb", "Mar", "Apr", "May", "June", "July", "Aug", "Sep", "Oct", "Nov", "Dec"]
    plt.figure(figsize=(10, 8))
    plt.plot(nomiMesi, trendMesi.values, color="#2b91c4", marker="o", linestyle="-", linewidth=2)
    plt.fill_between(nomiMesi, trendMesi.values,0, color="#2b91c4", alpha=0.3)
    plt.title("Trend annuale truffe", fontsize=20, weight="bold", pad=10, color="#2b91c4")
    plt.xlabel("MESE", weight="bold", color="#333333")
    plt.ylabel("NUMERO FRODI", weight="bold", color="#333333")
    plt.grid(True, linestyle="--")
    plt.show()
    nomiMesiCompleto = ["Gennaio", "Febbraio", "Marzo", "Aprile", "Maggio", "Giugno", "Luglio", "Agosto", "Settembre", "Ottobre", "Novembre", "Dicembre"]
    meseMax = trendMesi.idxmax()
    print("Il mese con più truffe è: " + nomiMesiCompleto[meseMax-1])

    print(C.COLORE_TITOLO + "\n\nINDAGINE CONCLUSA.\n\nUSCITA DAL SISTEMA DI SICUREZZA IN CORSO...")