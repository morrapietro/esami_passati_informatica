# la funzione restituisce un dizionario le cui chiavi sono i nomi delle citta e i valori
# associati alle chiavi sono la temperatura minima, la temperatura massima, l'umidita media e 
# la velocita media del vento
def leggi_file_sweden(file_sweden):
    try:

        # chiamo anche questa veriabile dizionario_svezia, come nel main perche tanto essendo una variabile
        # locale non interfesrisce con il resto
        dizionario_svezia = {}
        counter = 1 

        with open(file_sweden, "r", encoding="UTF-8") as infile:
            next(infile)

            for riga in infile:
                riga = riga.strip()
                campi = riga.split(",")

                nome_citta = campi[0]
                temperatura = float(campi[1])
                umidita = float(campi[2])
                velocita_vento = float(campi[3])

                if nome_citta not in dizionario_svezia:
                    dizionario_svezia[nome_citta] = [[temperatura], [temperatura], umidita, velocita_vento, counter]

                else:
                    dizionario_svezia[nome_citta][0].append(temperatura) 
                    dizionario_svezia[nome_citta][1].append(temperatura) 
                    dizionario_svezia[nome_citta][2] += umidita
                    dizionario_svezia[nome_citta][3] += velocita_vento 
                    dizionario_svezia[nome_citta][4] += 1 

            for citta in dizionario_svezia:
                dizionario_svezia[citta][0] = min(dizionario_svezia[citta][0])
                dizionario_svezia[citta][1] = max(dizionario_svezia[citta][1])
                dizionario_svezia[citta][2] = dizionario_svezia[citta][2] / dizionario_svezia[citta][4]
                dizionario_svezia[citta][3] = dizionario_svezia[citta][3] / dizionario_svezia[citta][4]

            return dizionario_svezia 
   
    except FileNotFoundError:
        print("ERRORE!!! FILE NON TROVATO")
        return

def handle_ricerche(dizionario_dati_svezia, ricerche):

    try:
        with open(ricerche, "r", encoding="UTF-8") as infile:

            dizionario_umidita = {}
            dizionario_vento = {}
            dizionario_temperatura = {}

            for riga in infile:
                riga = riga.strip()

                if len(riga) == 1:
                    if riga == 'U':
                        print("Rilevazioni per umidità media:")

                        for key in dizionario_dati_svezia:
                            dizionario_umidita[key] = dizionario_dati_svezia[key][2]

                        dizionario_umidita_ordinato = sorted(dizionario_umidita.items(), key=lambda item: item[0])

                        val_max = max(dizionario_umidita.values())
                        
                        for k in range(len(dizionario_umidita_ordinato)):
                            n_asterischi = int((20 * dizionario_umidita_ordinato[k][1])/val_max)
                            citta = dizionario_umidita_ordinato[k][0]
                            umidita = dizionario_umidita_ordinato[k][1]

                            print(f"{citta:<12} ({umidita:5.2f}): {'*'*n_asterischi}")

                        print()

                    
                    elif riga == 'V':
                        print("Rilevazioni per velocità media del vento:")

                        # 4.26 : 20 = 3.45 : x --> (20*3.45)/4.26

                        for key in dizionario_dati_svezia:
                            dizionario_vento[key] = dizionario_dati_svezia[key][3]

                        dizionario_vento_ordinato = sorted(dizionario_vento.items(), key=lambda item: item[0])

                        val_max = max(dizionario_vento.values())
                        
                        for k in range(len(dizionario_vento_ordinato)):
                            n_asterischi = int((20 * dizionario_vento_ordinato[k][1])/val_max)
                            citta = dizionario_vento_ordinato[k][0]
                            vento = dizionario_vento_ordinato[k][1]

                            print(f"{citta:<12} ({vento:5.2f}): {'*'*n_asterischi}")

                        print()

                    elif riga == 'T':
                        print("Rilevazioni per temperatura massima:")

                        for key in dizionario_dati_svezia:
                            dizionario_temperatura[key] = dizionario_dati_svezia[key][1]

                        dizionario_temperatura_ordinato = sorted(dizionario_temperatura.items(), key=lambda item: item[0])

                        val_max = max(dizionario_temperatura.values())
                        
                        for k in range(len(dizionario_temperatura_ordinato)):
                            n_asterischi = int((20 * dizionario_temperatura_ordinato[k][1])/val_max)
                            citta = dizionario_temperatura_ordinato[k][0]
                            temperatura = dizionario_temperatura_ordinato[k][1]

                            print(f"{citta:<12} ({temperatura:5.2f}): {'*'*n_asterischi}")

                        print()

                    else:
                        print(f"La statistica {riga} non è disponibile.")

                        print()

                else:
                    if riga in dizionario_dati_svezia:
                        print(f"Rilevazioni meteorologiche ad {riga}:")
                        print(f"- {'temperatura min':<15}: {dizionario_dati_svezia[riga][0]:5.2f}")
                        print(f"- {'temperatura max':<15}: {dizionario_dati_svezia[riga][1]:5.2f}")
                        print(f"- {'umidita':<15}: {dizionario_dati_svezia[riga][2]:5.2f}")
                        print(f"- {'velocita vento':<15}: {dizionario_dati_svezia[riga][3]:5.2f}")

                        print()

                    else:
                        print(f"Non sono disponibili rilevazioni meteorologiche a {riga}")

                        print()

    except FileNotFoundError:
        print("ERRORE!!! FILE NON TROVATO")
        return


def main():

    dizionario_svezia = leggi_file_sweden("sweden.csv")
    # chiave|nome_citta : valori|temp_min, temp_max, media_umidita, media_velocita_vento, counter
    # {'Alafors': [-4.2376470478142005, 11.358571461268834, 78.1127279269001, 2.5789686686884203, 134], 
    #  'Boden': [-19.055555555555557, 10.0, 93.67709850049773, 2.2586622623183246, 132], 
    #  'Lidkoping': [-6.989999771118164, 12.452857153756279, 80.23112173474831, 4.259043726676269, 135], 
    #  'Stockholm': [-9.819999694824219, 7.662222153610653, 80.21076146264495, 3.450173680594552, 130]}

    if dizionario_svezia is not None:
        handle_ricerche(dizionario_svezia, "ricerche.txt")

main()