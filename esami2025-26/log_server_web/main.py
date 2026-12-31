def read_web_log(file_web_log):

    with open(file_web_log, 'r', encoding='UTF-8') as infile:

        lista_accessi = []
        
        next(infile)

        for righe in infile:
            righe = righe.strip()
            campi = righe.split(',')

            timestamp = campi[0]
            client_ip= campi[1]
            resource = campi[2]
            response_code = int(campi[3])
            response_time = int(campi[4])

            accesso = [timestamp, client_ip, resource, response_code, response_time]

            lista_accessi.append(accesso)

        return lista_accessi
    
def totale_richieste(accessi):

    dizionario_resource = {}
    for riga in accessi:
        richiesta = riga[2]
        
        if richiesta not in dizionario_resource:
            dizionario_resource[richiesta] = 1

        else:
            dizionario_resource[richiesta] += 1

    return(dizionario_resource)


def richieste_diverse_da_200(accessi):

    dizionario_resource_diverse_da_200 = {}
    for riga in accessi:
        richiesta = riga[2]
        codice_risposta = riga[3]

        if codice_risposta != 200:

            if richiesta not in dizionario_resource_diverse_da_200:
                dizionario_resource_diverse_da_200[richiesta] = 1
        
            else: 
                dizionario_resource_diverse_da_200[richiesta] += 1

        else:
            if richiesta not in dizionario_resource_diverse_da_200:
                dizionario_resource_diverse_da_200[richiesta] = 0
        
            else: 
                dizionario_resource_diverse_da_200[richiesta] += 0

    return(dizionario_resource_diverse_da_200)

def prima_richiesta(diz_tot, diz_200):

    diz_prima_richiesta = {}

    for key in diz_tot:
        if key not in diz_prima_richiesta:
            diz_prima_richiesta[key] = [diz_tot[key], diz_200[key]]

    return diz_prima_richiesta

def cliente_richieste(accessi):

    dizionario_clienti = {}
    for riga in accessi:
        cliente = riga[1]
        risorsa = riga[2]
        
        if cliente not in dizionario_clienti:
            dizionario_clienti[cliente] = {}

        if risorsa not in dizionario_clienti[cliente]:
            dizionario_clienti[cliente][risorsa] = 1
        else:
            dizionario_clienti[cliente][risorsa] += 1

    dizionario_clienti_finale = {}

    for persona in dizionario_clienti:

        numero_piu_alto = 0
        miglior_chiave = None
        miglior_tentativo = None

        for key in dizionario_clienti[persona]:
            tentativo_attuale = dizionario_clienti[persona][key]

            if tentativo_attuale > numero_piu_alto:
                numero_piu_alto = tentativo_attuale
                miglior_chiave = key

        miglior_tentativo = [miglior_chiave, numero_piu_alto]

        dizionario_clienti_finale[persona] = miglior_tentativo

    return(dizionario_clienti_finale)


def stampa(diz_prima, diz_seconda):
    print("=== STATISTICHE PER RISORSA ===")
    for key in diz_prima:
        print(f"{key}:")
        print(f"  - Richieste totali: {diz_prima[key][0]}")
        print(f"  - Errori (non 200): {diz_prima[key][1]}")
    print(' ')

    print('=== STATISTICHE PER CLIENT ===')
    for chiave in diz_seconda:
        print(f"{chiave}:")
        print(f"  - Risorsa più richiesta: {diz_seconda[chiave][0]} ({diz_seconda[chiave][1]} volte)")
    print(' ')

def main():
    lista_accessi = read_web_log("web_log.csv")

    t =totale_richieste(lista_accessi)
    r = richieste_diverse_da_200(lista_accessi)
    d = prima_richiesta(t, r)
    c = cliente_richieste(lista_accessi)

    stampa(d, c)


main()

