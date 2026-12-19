# funzione che legge file runners.csv e restituisce un dizionario le cui chiavi sono i codici 
# dei runner e i valori associati alla chiave gli altri valori
def read_runners(file_runners):

    dizionario_runners = {}
    with open(file_runners, 'r', encoding='UTF-8') as infile:
        for riga in infile:
            riga =riga.strip()
            campi = riga.split(',')

            codice_runner = campi[0]
            nome_runner = campi[1]
            livello_runner = campi[2]
            
            dizionario_runners[codice_runner] = [nome_runner, livello_runner]

        return dizionario_runners     

# funzione che legge file pacchetti.csv e restituisce un dizionario le cui chiavi sono i codici
# dei runner e i valori associati alla chiave gli altri valori
def read_pacchetti(file_pacchetti):

    dizionario_pacchetti = {}
    with open(file_pacchetti, 'r', encoding='UTF-8') as infile:
        for riga in infile:
            riga = riga.strip()
            campi = riga.split(',')

            codice_pacchetto = campi[0]
            id_runner = campi[1]
            tag = campi[2]
            dimensione = campi[3]

            dizionario_pacchetti[codice_pacchetto] = [id_runner, tag, dimensione]

        return dizionario_pacchetti 

# funzione che esegue il punto 1
# -> dizionario le cui chiavi sono i tag e come unico valore ha i bytes
def calcola_byte_per_tag(dict_pacchetti):

    diz_tag = {}

    for key in dict_pacchetti:
        tag = dict_pacchetti[key][1]
        byte = int(dict_pacchetti[key][2])


        if tag not in diz_tag:
            diz_tag[tag] = byte
        else:
            diz_tag[tag] += byte

    diz_tag_ordinato = sorted(diz_tag.items())

    for elemento in range(len(diz_tag_ordinato)):
        print(f"TAG {diz_tag_ordinato[elemento][0]}: {diz_tag_ordinato[elemento][1]} bytes")
    print()

# funzione che esegue il punto 2
# -> algoritmo iterativo
def runner_piu_pericoloso(dict_runners, dict_pacchetti):

    diz_byte = {}

    for key_runner in dict_runners:
        for key_pacchetto in dict_pacchetti:

            if key_runner == dict_pacchetti[key_pacchetto][0] and dict_pacchetti[key_pacchetto][1] == 'OMEGA':

                id_runner = key_runner
                byte_rubati = int(dict_pacchetti[key_pacchetto][2])

                if id_runner not in diz_byte:
                    diz_byte[id_runner] = byte_rubati
                else:
                    diz_byte[id_runner] += byte_rubati

    id_miglior_runner = None
    maggior_byte_rubati = -1

    #{
    # '1': 1200, '2': 200, '3': 300, '4': 750, '5': 2000, '6': 50, '8': 7500, '9': 100, 
    # '10': 900, '11': 10, '13': 0, '14': 500, '15': 850
    #}

    for chiave in diz_byte:
        codice_runner = chiave
        byte_rubati = int(diz_byte[chiave])

        if byte_rubati > maggior_byte_rubati:
            id_miglior_runner = codice_runner
            maggior_byte_rubati = byte_rubati

    if id_miglior_runner is not None:
        print(f"Runner più pericoloso:")
        print(f"{dict_runners[id_miglior_runner][0]} (Livello {dict_runners[id_miglior_runner][1]}) - OMEGA trasferiti: {maggior_byte_rubati}")
        print()
    else:
        print("Nessuno ha trasferito pacchetti 'OMEGA'")
        print()

def main():
    
    dizionario_runners = read_runners('runners.csv')
    #print(dizionario_runners)

    dizioanrio_pacchetti = read_pacchetti('pacchetti.csv')
    #print(dizioanrio_pacchetti)

    calcola_byte_per_tag(dizioanrio_pacchetti)

    runner_piu_pericoloso(dizionario_runners, dizioanrio_pacchetti)

main()