def ficha(nome='<desconhecido>', gols=0):
    print(f"O jogador {nome} fez {gols} gol(s) no campeonato")


# Programa Principal
jogador = str(input("Digite o nome do jogador: "))
gols = str(input("Coloque a quantidade de gols: "))

if gols.isnumeric():
    gols = int(gols)
else:
    gols = 0

if jogador.strip() == '':
    ficha(gols=gols)
else:
    ficha(jogador, gols)
