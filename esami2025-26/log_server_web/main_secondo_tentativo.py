def read_file(file):

    lista_accessi = []
    with open(file, 'r', encoding='UTF-8') as infile:
        next(infile)

        for riga in infile:
            riga = riga.strip()
            campi = riga.split(',')

            lista_accessi.append([campi[0], campi[1], campi[2], campi[3], campi[4]])

    return lista_accessi


def tot_richieste(tabella_accessi):

    diz_tot_richieste = {}
    for riga in tabella_accessi:
        risorsa = riga[2]

        if risorsa not in diz_tot_richieste:
            diz_tot_richieste[risorsa] = 1

        else:
            diz_tot_richieste[risorsa] += 1

    return diz_tot_richieste


def duecento_diverso_richieste(tabella_accessi):
    
    diz_richieste_diverse_da_duecento = {}
    for riga in tabella_accessi:
        risorsa = riga[2]
        response_code = int(riga[3])

        if risorsa not in diz_richieste_diverse_da_duecento and response_code !=200:
            diz_richieste_diverse_da_duecento[risorsa] = 1

        elif risorsa not in diz_richieste_diverse_da_duecento and response_code == 200:
            diz_richieste_diverse_da_duecento[risorsa] = 0

        elif risorsa in diz_richieste_diverse_da_duecento and response_code != 200:
            diz_richieste_diverse_da_duecento[risorsa] += 1

        else: 
            diz_richieste_diverse_da_duecento[risorsa] += 0

    return diz_richieste_diverse_da_duecento


def prima_richiesta(diz_tot_r, diz_duecento_r):

    diz_prima_richiesta = {}
    for key in diz_tot_r:
        diz_prima_richiesta[key] = [diz_tot_r[key], diz_duecento_r[key]]

    return diz_prima_richiesta

def cliente_x_risorsa(tabella_accessi):

    diz_clienti = {}
    for riga in tabella_accessi:
        cliente = riga[1]
        risorsa = riga[2]

        if cliente not in diz_clienti:
            diz_clienti[cliente] = {}

        if risorsa not in diz_clienti[cliente]:
            diz_clienti[cliente][risorsa] = 1
        else:
            diz_clienti[cliente][risorsa] += 1

    diz_clienti_finale = {}
    for client in diz_clienti:

        numero_piu_alto = 0
        miglior_risorsa = None
        miglior_combinazione = None

        for resource in diz_clienti[client]:
            if diz_clienti[client][resource] > numero_piu_alto:
                numero_piu_alto = diz_clienti[client][resource]
                miglior_risorsa = resource

        miglior_combinazione = [miglior_risorsa,numero_piu_alto]
        diz_clienti_finale[client] = miglior_combinazione

    return diz_clienti_finale


def stampa(prima_richiesta, seconda_richiesta):

    print('=== STATISTICHE PER RISORSA ===')
    for risorsa in prima_richiesta:
        print(f"{risorsa}:")
        print(f"  - Richieste totali: {prima_richiesta[risorsa][0]}")
        print(f"  - Errori (non 200): {prima_richiesta[risorsa][1]}")
    
    print('')

    print('=== STATISTICHE PER CLIENT ===')
    for cliente in seconda_richiesta:
        print(f"{cliente}:")
        print(f"  - Risorsa più richiesta: {seconda_richiesta[cliente][0]} ({seconda_richiesta[cliente][1]} volte)")

    print('')

def main():

    r = read_file('web_log.csv')
    t = tot_richieste(r)
    d = duecento_diverso_richieste(r)
    p = prima_richiesta(t, d)
    c = cliente_x_risorsa(r)

    stampa(p, c)
    




main()