# -*- coding: utf-8 -*-
# Juego de ahorcado
import random

def inicio(atril, hanger):
    number = random.randint(0,7) #Genera un numero entre 0 y 6, no 7
    if number == 7:
        number = 6
    Words = ['murcielago','orquesta','alexander','sonia','amorcito','hermoso','universidad']
    misteryWord = Words[number]
    gion = ['-'] # un guion
    MW = list(misteryWord) # pasar string to list
    MWl = len(MW) # numero de letras en MW
    MWg = gion*MWl # list de guiones. Número de guiones igual al número de letras
    gionStr = ''.join(MWg)
    print('\n\t {}\n'.format(gionStr))

    i = 0
    while i < 7:
        l = str(input('\n Introduzca una letra: '))
                
        n = 0 # conteo de letras matching
        for k in range(MWl):
            if l == MW[k]:
                MWg[k] = l
                gionStr=''.join(MWg)
                n = n + 1

        if n == 0:
            i = i + 1

        if i == 1:
            atril[2]=hanger[0]

        if i == 2:
            atril[3]=hanger[1]
        
        if i == 3:
            atril[3]=hanger[2]

        if i == 4:
            atril[3]=hanger[3]

        if i == 5:
            atril[4]=hanger[4]

        if i == 6:
            atril[5]=hanger[5]

        if i == 7:
            atril[5]=hanger[6]

        for j in range(len(atril)):
            print('{}'.format(atril[j]))


        #print('Contador = {}\n'.format(i))
        print('\n\t {}\n'.format(gionStr))

        if gionStr == misteryWord:
            print('\n\n Excelente. ¡¡Has Ganado!!\n\n\n')
            i = 20
        
        if i == 7:
            print('\n\n Lo siento. Perdiste.\n')
            print('La palabra correcta era "{}" \n\n\n'.format(misteryWord))




if __name__ == '__main__':
    print('')
    print('╔═════════════════════════════════════════╗')
    print('║            JUEGO DE AHORCADO            ║')
    print('║                By AlexGC                ║')
    print('║                             01 OCT 2019 ║')
    print('╚═════════════════════════════════════════╝')
    print('')
    #print('\n Regla: si el contador llega a 6, pierdes.')
    

    #ahorcado = ['+---+',
    #            '|   |',
    #            '0   |',
    #           '/|\  |',
    #            '|   |',
    #           '/ \  |',
    #                '=========']


    atril1 = [' +---+']
    atril2 = [' |   |']
    atril3 = ['     |']
    atril4 = ['     |']
    atril5 = ['     |']
    atril6 = ['     |']
    atril7 = ['     =========']

    atril1 = [' +---+']
    atril2 = [' |   |']
    hange1 = [' 0   |']
    hange2 = [' |   |']
    hange3 = ['/|   |']
    hange4 = ['/|\\  |']
    hange5 = [' |   |']
    hange6 = ['/    |']
    hange7 = ['/ \\  |']
    atril7 = ['     =========']

    atril = atril1 + atril2 + atril3 + atril4 + atril5 + atril6 + atril7
    hanger = hange1 + hange2 + hange3 + hange4 + hange5 + hange6 + hange7

    #for i in range(len(hanger)):
    #    print('{}'.format(hanger[i]))

    inicio(atril,hanger)
    



