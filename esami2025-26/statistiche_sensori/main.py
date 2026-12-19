from math import sqrt

# a partire dal file txt a ogni sensore associo i dati assegnatigli 
def crea_dizonario_per_sensore(file_sensori):
    dizionario_sensori = {}

    with open(file_sensori, 'r', encoding='UTF-8') as infile:

        for riga in infile:
            riga = riga.strip()
            campi = riga.split()

            if len(campi) > 1:
                nome_sensore = campi[1]

                if nome_sensore not in dizionario_sensori:
                    dizionario_sensori[nome_sensore] = []

            else: 
                dizionario_sensori[nome_sensore].append(float(campi[0]))

        return dizionario_sensori

# restituisce un dizionario a cui a ogni sensore associo, il numero di letture, la
# sua media e la sua deviazione standard
def calcola_numeroLetture_media_deviazioneStandard(dizionario_dati_grezzi):

    dizionario_lett_media_dev = {}

    for key in dizionario_dati_grezzi:

        num_letture = len(dizionario_dati_grezzi[key])
        media = (sum(dizionario_dati_grezzi[key])) / num_letture

        somma_elementi = 0
        for xi in dizionario_dati_grezzi[key]:
            elemento = (xi - media)**2
            somma_elementi += elemento

        deviazione_standard = sqrt(somma_elementi/(num_letture))

        dizionario_lett_media_dev[key] = [num_letture, media, deviazione_standard]

    return dizionario_lett_media_dev


def max_min_letture(dizionario):

    '''
    dizionario_letture = {}

    for chiave in dizionario:
        dizionario_letture[chiave] = dizionario[chiave][0]

    ordinato = sorted(dizionario_letture.items(), key=lambda item: item[1], reverse=True)
    
    print(f"Sensore con il numero massimo di letture: {ordinato[0][0]} ({ordinato[0][1]})")
    print(f"Sensore con il numero minimo di letture: {ordinato[len(ordinato) - 1][0]} ({ordinato[len(ordinato) - 1][1]}) ")
    print()
    '''

    minimo = 'x'
    valore_minimo = 1000

    for chiave in dizionario:

        minimo_attuale = chiave
        valore_minimo_attuale = dizionario[chiave][0]

        if valore_minimo_attuale < valore_minimo:
            valore_minimo = valore_minimo_attuale
            minimo = minimo_attuale
        else:
            pass
    
    

    massimo = 'y'
    valore_massimo = -1

    for key in dizionario:

        massimo_attuale = key
        valore_massimo_attuale = dizionario[key][0]

        if valore_massimo_attuale > valore_massimo:
            valore_massimo = valore_massimo_attuale
            massimo = massimo_attuale
        else:
            pass
    
    print(f"Sensore con il numero massimo di letture: {massimo} ({valore_massimo}) ")
    print(f"Sensore con il numero minimo di letture: {minimo} ({valore_minimo}) ")
    print()

    

def max_media_e_deviazioneStandard(dizionario):

    dizionario_media = {}
    for chiave in dizionario:
        dizionario_media[chiave] = dizionario[chiave][1]

    ordinato_media = sorted(dizionario_media.items(), key=lambda item: item[1], reverse=True)
    #print(ordinato_media)
    print(f"Sensore con la media più alta: {ordinato_media[0][0]} ({ordinato_media[0][1]:.2f})")

    dizionario_dev = {}
    for key in dizionario:
        dizionario_dev[key] = dizionario[key][2]

    ordinato_dev = sorted(dizionario_dev.items(), key=lambda item: item[1], reverse=True)
    print(f"Sensore con la deviazione standard più alta: {ordinato_dev[0][0]} ({ordinato_dev[0][1]:.2f})")
    print()


# restituisce un  dizionario in cui raggruppo i vari sensori per 
# categoria (temperatura e pressione)
def crea_dizionario_per_categoria(dizionario):

    dizionario_pres = {}
    dizionario_temp = {}
    for element in dizionario.items():
        if element[0].startswith('W'):
            dizionario_pres[element[0]] = element[1][0]
        else:
            dizionario_temp[element[0]] = element[1][0]

    diz_pres_ordinato = sorted(dizionario_pres.items(), key=lambda item: item[0])
    print("Sensori di Pressione:")
    for j in range(len(diz_pres_ordinato)):
        print(f"{diz_pres_ordinato[j][0]:8} {diz_pres_ordinato[j][1]}")
    print()

    diz_temp_ordinato = sorted(dizionario_temp.items(), key=lambda item: item[0])
    print("Sensori di Temperatura:")
    for k in range(len(diz_temp_ordinato)):
        print(f"{diz_temp_ordinato[k][0]:8} {diz_temp_ordinato[k][1]}") 
    print()


def main():
    dizionario_sensori = crea_dizonario_per_sensore("readings.txt")

    dizionario_lett_med_dev = calcola_numeroLetture_media_deviazioneStandard(dizionario_sensori)
    dizionario_lett_med_dev_ordinato = sorted(dizionario_lett_med_dev.items(), key=lambda item: item[1], reverse=True)
    dizionario_lett_med_dev_ordinato = dict(dizionario_lett_med_dev_ordinato)
    for k in dizionario_lett_med_dev_ordinato:
        print(f"{k:10}: ({dizionario_lett_med_dev_ordinato[k][0]}) Media = {dizionario_lett_med_dev_ordinato[k][1]:8.2f} Deviazione Standard: {dizionario_lett_med_dev_ordinato[k][2]:8.2f}")
    print()

    max_min_letture(dizionario_lett_med_dev)

    max_media_e_deviazioneStandard(dizionario_lett_med_dev)

    crea_dizionario_per_categoria(dizionario_lett_med_dev)
main()