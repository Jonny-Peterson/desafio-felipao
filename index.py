nomeHeroi = input("Digite o nome do herói: ")
xpHeroi = int(input("Digite a quantidade de XP do herói: "))

if xpHeroi < 1000:
    nivel = "Ferro"
elif xpHeroi <= 2000:
    nivel = "Bronze"
elif xpHeroi <= 5000:
    nivel = "Prata"
elif xpHeroi <= 7000:
    nivel = "Ouro"
elif xpHeroi <= 8000:
    nivel = "Platina"
elif xpHeroi <= 9000:
    nivel = "Ascendente"
elif xpHeroi <= 10000:
    nivel = "Imortal"
else:
    nivel = "Radiante"

print(f"O Herói de nome {nomeHeroi} está no nível de {nivel}")