import duckdb # importo il modulo duckdb per connettermi al database DuckDB

con = duckdb.connect("chinook.duckdb") # connetto al database DuckDB chiamato "chinook.duckdb"

con.execute("CREATE SCHEMA IF NOT EXISTS raw") # creo lo schema "raw" se non esiste già

con.sql("SHOW ALL TABLES").show() # mostra tutte le tabelle presenti nel database DuckDB

table = [ # lista delle tabelle da creare nel database DuckDB
    "Album", 
    "Artist", 
    "Customer", 
    "Employee", 
    "Genre", "Invoice", 
    "InvoiceLine", "MediaType", 
    "Playlist", 
    "PlaylistTrack", 
    "Track"
]

for nome in table: # Senza scrivere ogni tabella manualmente volevo usare un ciclo, ma non conoscevo la sintassi. Qui mi sono fatto aiutare dall'ia 
    con.execute(f"""
        CREATE OR REPLACE TABLE raw.{nome} AS
        SELECT * FROM read_csv_auto('data/raw/chinook.{nome}.csv')
    """) 
    print("Caricata:", nome)

# Uguale a prima, ma invece di caricare le tabelle, le descrivo.
for nome in table:
    print(f"\n TABELLA: {nome} ")

    colonne = con.execute(f'DESCRIBE raw."{nome}"').fetchall()

    for colonna in colonne:
        print(colonna)

con.close() # chiudo la connessione al database DuckDB