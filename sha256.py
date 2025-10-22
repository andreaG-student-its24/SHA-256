import hashlib

def calcola_sha256(nome_file):
    """
    Calcola l'hash SHA256 di un file.
    """
    # 1. Creiamo un nuovo oggetto hash SHA256
    # Questo è il nostro "calcolatore"
    hash_sha256 = hashlib.sha256()

    try:
        # 2. Apriamo il file in modalità lettura binaria ('rb')
        # Il 'with' gestisce automaticamente l'apertura e la chiusura del file
        with open(nome_file, "rb") as f:
            
            # NOTA PER FILE GRANDI:
            # Per evitare di caricare file enormi (Gigabyte!)
            # tutti in memoria, possiamo leggerli "a pezzi" (chunks)
            # in un ciclo 'while'.
            
            # Leggiamo il primo pezzo (64kb)
            chunk = f.read(65536) #numero di byte da leggere per volta
            
            while chunk:
                # 3. Aggiorniamo l'hash con il pezzo di dati
                hash_sha256.update(chunk)
                
                # Leggiamo il pezzo successivo
                chunk = f.read(65536)

        # 4. Otteniamo l'hash finale come stringa esadecimale
        hash_finale = hash_sha256.hexdigest()
        
        return hash_finale

    except FileNotFoundError:
        # Gestiamo il caso in cui il file non esista
        return f"ERRORE: Il file '{nome_file}' non è stato trovato."
    except Exception as e:
        # Gestiamo altri possibili errori
        return f"Si è verificato un errore: {e}"

# --- Esecuzione del programma ---

# Specifica qui il nome del file che vuoi analizzare
file_da_analizzare = "mio_file.txt" 

# (Prima di eseguire, crea un file chiamato "mio_file.txt" 
# nella stessa cartella dello script e scrivici dentro qualcosa)

# Calcoliamo l'hash
risultato_hash = calcola_sha256(file_da_analizzare)

# Stampiamo il risultato
print(f"File: {file_da_analizzare}")
print(f"SHA256: {risultato_hash}")