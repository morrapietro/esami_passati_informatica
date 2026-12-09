def read_corse(file_corse):

    result = []
    with open(file_corse, 'r', encoding='UTF-8') as infile:
        for riga in infile:
            riga = riga.strip()
            campi = riga.split()

            result.append(campi)

    return result
#[
# ['R101', 'Torino:08:00', 'Chivasso:08:18', 'Santhia:08:40', 'Vercelli:08:55', 'Novara:09:10', 'Oleggio:09:25', 'SestoCalende:09:40', 'Gallarate:09:55', 'Busto:10:05', 'Milano:10:20'], 
# ['R102', 'Milano:07:45', 'Rho:07:58', 'Legnano:08:10', 'Busto:08:18', 'Gallarate:08:28', 'SestoCalende:08:42', 'Oleggio:08:55', 'Novara:09:10', 'Vercelli:09:28', 'Santhia:09:45'], 
# ['R103', 'Novara:10:00', 'Oleglio:10:13', 'SestoCalende:10:28', 'Gallarate:10:42', 'Busto:10:55', 'Legnano:11:05', 'Rho:11:18', 'Milano:11:35'], 
# ['R104', 'Vercelli:11:20', 'Novara:11:35', 'Oleggio:11:48', 'SestoCalende:12:02', 'Gallarate:12:18', 'Busto:12:30', 'Legnano:12:42', 'Rho:12:55', 'Milano:13:10'], 
# ['R105', 'Santhia:12:15', 'Vercelli:12:30', 'Novara:12:45', 'Gallarate:13:10', 'Busto:13:20', 'Rho:13:35', 'Milano:13:50'], 
# ['R106', 'Milano:15:00', 'Gallarate:15:38', 'SestoCalende:15:52', 'Oleggio:16:05', 'Novara:16:20', 'Vercelli:16:40', 'Santhia:16:55', 'Chivasso:17:15', 'Torino:17:35']
# ]

def converti_in_minuti(orario):
    ore_in_minuti = int(orario[:2])*60
    tot = ore_in_minuti + int(orario[3:])
    return tot

def operazione_1(corse):

    insieme_stazioni = set()

    for riga in corse:
        for elemento in riga[1: ]:
            elemento = elemento.strip()
            campi = elemento.split(':')

            insieme_stazioni.add(campi[0])

    insieme_stazioni_ordinato = sorted(insieme_stazioni)
    return insieme_stazioni_ordinato

def genera_dizionario_corse(corse):
    
    dizionario_corse_provvisorio = {}

    for riga in range(len(corse)):
        dizionario_corse_provvisorio[corse[riga][0]] = corse[riga][1: ]
    #{
    # 'R101': ['Torino:08:00', 'Chivasso:08:18', 'Santhia:08:40', 'Vercelli:08:55', 'Novara:09:10', 'Oleggio:09:25', 'SestoCalende:09:40', 'Gallarate:09:55', 'Busto:10:05', 'Milano:10:20'], 
    # 'R102': ['Milano:07:45', 'Rho:07:58', 'Legnano:08:10', 'Busto:08:18', 'Gallarate:08:28', 'SestoCalende:08:42', 'Oleggio:08:55', 'Novara:09:10', 'Vercelli:09:28', 'Santhia:09:45'], 
    # 'R103': ['Novara:10:00', 'Oleglio:10:13', 'SestoCalende:10:28', 'Gallarate:10:42', 'Busto:10:55', 'Legnano:11:05', 'Rho:11:18', 'Milano:11:35'], 
    # 'R104': ['Vercelli:11:20', 'Novara:11:35', 'Oleggio:11:48', 'SestoCalende:12:02', 'Gallarate:12:18', 'Busto:12:30', 'Legnano:12:42', 'Rho:12:55', 'Milano:13:10'], 
    # 'R105': ['Santhia:12:15', 'Vercelli:12:30', 'Novara:12:45', 'Gallarate:13:10', 'Busto:13:20', 'Rho:13:35', 'Milano:13:50'], 
    # 'R106': ['Milano:15:00', 'Gallarate:15:38', 'SestoCalende:15:52', 'Oleggio:16:05', 'Novara:16:20', 'Vercelli:16:40', 'Santhia:16:55', 'Chivasso:17:15', 'Torino:17:35']
    #}

    dizionario_corse = {}
    for key in dizionario_corse_provvisorio:
        dizionario_corse[key] = []
        for elementi in dizionario_corse_provvisorio[key]:
            elementi = elementi.strip()
            campi = elementi.split(':')

            stazione = campi[0]
            ora = campi[1]
            minuti = campi[2]
            time = f"{ora}:{minuti}"

            lista= []

            lista.append(stazione)
            lista.append(time)
            lista.append(converti_in_minuti(time))

            dizionario_corse[key].append(lista)
    # {
    # 'R101': [['Torino', '08:00', 480], ['Chivasso', '08:18', 498], ['Santhia', '08:40', 520], ['Vercelli', '08:55', 535], ['Novara', '09:10', 550], ['Oleggio', '09:25', 565], ['SestoCalende', '09:40', 580], ['Gallarate', '09:55', 595], ['Busto', '10:05', 605], ['Milano', '10:20', 620]], 
    # 'R102': [['Milano', '07:45', 465], ['Rho', '07:58', 478], ['Legnano', '08:10', 490], ['Busto', '08:18', 498], ['Gallarate', '08:28', 508], ['SestoCalende', '08:42', 522], ['Oleggio', '08:55', 535], ['Novara', '09:10', 550], ['Vercelli', '09:28', 568], ['Santhia', '09:45', 585]], 
    # 'R103': [['Novara', '10:00', 600], ['Oleglio', '10:13', 613], ['SestoCalende', '10:28', 628], ['Gallarate', '10:42', 642], ['Busto', '10:55', 655], ['Legnano', '11:05', 665], ['Rho', '11:18', 678], ['Milano', '11:35', 695]], 
    # 'R104': [['Vercelli', '11:20', 680], ['Novara', '11:35', 695], ['Oleggio', '11:48', 708], ['SestoCalende', '12:02', 722], ['Gallarate', '12:18', 738], ['Busto', '12:30', 750], ['Legnano', '12:42', 762], ['Rho', '12:55', 775], ['Milano', '13:10', 790]], 
    # 'R105': [['Santhia', '12:15', 735], ['Vercelli', '12:30', 750], ['Novara', '12:45', 765], ['Gallarate', '13:10', 790], ['Busto', '13:20', 800], ['Rho', '13:35', 815], ['Milano', '13:50', 830]], 
    # 'R106': [['Milano', '15:00', 900], ['Gallarate', '15:38', 938], ['SestoCalende', '15:52', 952], ['Oleggio', '16:05', 965], ['Novara', '16:20', 980], ['Vercelli', '16:40', 1000], ['Santhia', '16:55', 1015], ['Chivasso', '17:15', 1035], ['Torino', '17:35', 1055]]
    # }

    return dizionario_corse


def operazione_2(dizionario_corse_generato, citta_arrivo, orario):

    result = []
    for chiave in dizionario_corse_generato:
        for tripla in dizionario_corse_generato[chiave]:
            if citta_arrivo in tripla and tripla[2] >= converti_in_minuti(orario):
                result.append(f"{chiave} {tripla[1]}: diretto a {dizionario_corse_generato[chiave][len(dizionario_corse_generato[chiave])-1][0]}")

    return result


def operazione_3(dizionario_corse_generato, citta_partenza, citta_arrivo, orario):
    
    result = [] # migliore = nessuno
    result_attuale = []
    for chiave in dizionario_corse_generato:
        # per ogni treno
        for tripla in range(len(dizionario_corse_generato[chiave])):
            # se questo treno offre un viaggio valido
            if citta_partenza in dizionario_corse_generato[chiave][tripla] and  dizionario_corse_generato[chiave][tripla][2] >= converti_in_minuti(orario):
                for tripletta in  range(tripla + 1, len( dizionario_corse_generato[chiave])):
                    if citta_arrivo in dizionario_corse_generato[chiave][tripletta]:
                        # calcola durata
                        treno = chiave
                        orario_partenza = dizionario_corse_generato[chiave][tripla][1]
                        orario_arrivo = dizionario_corse_generato[chiave][tripletta][1]
                        durata_viaggio = (converti_in_minuti(orario_arrivo) - converti_in_minuti(orario_partenza))
                        ore_durata_viaggio = durata_viaggio // 60
                        minuti_durata_viaggio = durata_viaggio - (ore_durata_viaggio * 60)
                        durata_viaggio_formatta = f"{ore_durata_viaggio}h {minuti_durata_viaggio}min"

                        result_attuale = [treno, orario_partenza, orario_arrivo, durata_viaggio_formatta, durata_viaggio]

                        if result == [] or result_attuale[4] < result[4]:
                            result = result_attuale.copy()

    if result == []:
        return None
    return result

def read_operazioni(file_operazioni):

    with open(file_operazioni, 'r', encoding='UTF-8') as infile:

        corse = read_corse('corse.txt')

        for riga in infile:
            riga = riga.strip()
            campi = riga.split()

            if campi[0] == 'Stazioni':
                print("Elenco ordinato delle stazioni servite: ")
                elenco_delle_stazioni = operazione_1(corse)
                print('|', end=' ')
                for i in elenco_delle_stazioni:
                    print(i,'|', end=' ')
                print()
                print()

            elif campi[0] == 'Orario':
                citta_arrivo = campi[1]
                orario_in_poi = campi[2]
                print(f"Orario per la stazione {citta_arrivo} dalle {orario_in_poi} in poi:")
                for j in operazione_2(genera_dizionario_corse(corse), citta_arrivo, orario_in_poi):
                    print(j)

                print()
                

            elif campi[0] == 'Viaggio':
                citta_di_partenza = campi[1]
                citta_di_arrivo = campi[3]
                orario_da_in_poi = campi[2]

                viaggio_breve = operazione_3(genera_dizionario_corse(corse), citta_di_partenza, citta_di_arrivo, orario_da_in_poi)

                if viaggio_breve is not None:
                    print(f"Viaggio più breve da {citta_di_partenza} a {citta_di_arrivo} dalle {orario_da_in_poi} in poi")
                    print(f"Treno: {viaggio_breve[0]}")
                    print(f"Partenza: {citta_di_partenza} {viaggio_breve[1]}; Arrivo: {citta_di_arrivo} {viaggio_breve[2]}; Durata viaggio: {viaggio_breve[3]}")

                    print()

                else:
                    print("Non ci sono treni diretti tra le stazioni inserite dopo l’orario specificato.")

                    print()



    # [['Stazioni'], 
    # ['Orario', 'Gallarate', '10:00'], 
    # ['Viaggio', 'Novara', '11:00', 'Milano']]

def main():

    read_corse('corse.txt')
    read_operazioni('operazioni.txt')

main()