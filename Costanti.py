#sono presenti tutte le costanti relative ai colori, al testo, ai parametri di gioco

from colorama import Fore, Style

BOLD = "\033[1m"
END = "\033[0m"

BOLD_RED = BOLD + Fore.RED
BOLD_GREEN = BOLD + Fore.GREEN
BOLD_YELLOW = BOLD + Fore.YELLOW
BOLD_BLUE = BOLD + Fore.BLUE
BOLD_CYAN = BOLD + Fore.CYAN
BOLD_MAGENTA = BOLD + Fore.MAGENTA
BOLD_WHITE = BOLD + Fore.WHITE
END_COLORE = Style.RESET_ALL + END

COLORE_TITOLO = BOLD_BLUE
COLORE_TITOLO_SECONDARIO = BOLD_CYAN
COLORE_ERRORE = BOLD_RED
COLORE_AVVISO = BOLD_YELLOW
COLORE_IMPORTANTE = BOLD_WHITE

filepath = "bank.csv"
filepathDestinazione = "bank_cleaned.csv"

MESSAGGIO_LETTURA_FILE = COLORE_IMPORTANTE + "\nLettura del dataset in corso, attendere..."

MESSAGGIO_INVIO_PER_CONTINUARE =  COLORE_IMPORTANTE + "\n--Premi invio per continuare--\n"
MESSAGGIO_ERRORE_INVIO_PER_CONTINUARE =  COLORE_ERRORE + "\n--Tasto errato, premi invio per continuare--\n"

MESSAGGIO_AVVIO_ANALISI = COLORE_AVVISO + "Avvio analisi"
PUNTO_AVVISO = COLORE_AVVISO + "."