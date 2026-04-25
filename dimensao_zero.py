import random

energia = 100
distancia = 0
inventario = []
clima = "Bom"
jogando = True

while jogando == True and energia > 0:
    print(f'{'=' * 3} DIMENSÃO ZERO {'=' * 3}\nStatus -> Energia restante {energia}% | Distância: {distancia}km | Clima: {clima}')
    try:
        escolha = int(input('1. Explorar | 2. Descansar | 3. Desistir\nEscolha: '))
    except ValueError:
        print('Por favor escolha um número.')
        continue
    match escolha:
        case 1:
            if energia > 20 and clima != 'Tempestade':
                distancia += 10
                print("\n> Você avançou 10km!")
                energia -= 15
                evento = random.choice(['Nada', 'Item', 'Monstro'])
                if evento == 'Item':
                    print("> Evento: Você encontrou um Item! (Espada adicionada)\n")
                    inventario.append('Espada')
                elif evento == 'Monstro':
                    if "Espada" in inventario or energia > 50:
                        print('> Evento: Você foi atacado por um monstro! (-20 de Energia)\n')
                        energia -= 20
                    else:
                        print('> Evento: Você foi atacado por um monstro e acabou se perdendo na Dimensão Zero para sempre! (Game Over)\n')
                        jogando = False
                else:
                    print("> Evento: Nada!\n")
            else:
                print("\n> Você é distraído por uma ovelha.\n")
        case 2:
            print('\n> Você descansou e recuperou energia.')
            energia += 25
            if energia > 100:
                energia = 100
            clima = random.choice(['Bom', 'Tempestade', 'Frio'])
            print(f'> O tempo fechou. Novo clima: {clima}\n')
        case 3:
            jogando = False
            print(f'> Depois de {distancia}km percorridos, você desistiu no meio de sua jornada.')
        case _:
            print('\nPor favor escolha um número válido.\n')
            continue
    if distancia >= 50:
        print("> Você encontrou o portal e escapou da Dimensão Zero!")
        break

if energia <= 0:
    print('> Sua energia acabou. Você se perdeu para sempre... Game Over.')