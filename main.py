import random
import art


print(art.logo)
hand = []
house = []
cards = [11,2,3,4,5,6,7,8,9,10,10,10,10]
def draw_hand():
    c1 = random.choice(cards)
    return c1
def calcular_carta(lista):
    for carta in lista:
        if carta == 11 and sum(lista) > 21 :
            lista.remove(11)
            lista.append(1)
    return sum(lista)


def finalizar():
    soma_hand = calcular_carta(hand)
    while (sum(house) < 17 or sum(house) < soma_hand):
        house.append(draw_hand())
    soma_house = calcular_carta(house)
    if soma_house > 21:
        print("voce ganhou!")
        print(f"casa: {house}, somando {sum(house)}")
        loop()
    elif soma_house > soma_hand and soma_house < 21:
        print("voce perdeu!")
        print(f"casa: {house}, somando {sum(house)}")
    elif soma_hand == soma_house:
        print("voce empatou!")
        print(f"casa: {house}, somando {sum(house)}")
    elif soma_house < soma_hand :
        print("voce ganhou!")
        print(f"casa: {house}, somando {sum(house)}")
    else :
        house.append(draw_hand())
        finalizar()
    loop()



def pedir_carta():
    hand.append(draw_hand())
    print(f"sua mão : {hand}, somando {sum(hand)}")
    if sum(hand) > 21:
        print("voce perdeu!")
        house.append(draw_hand())
        print(f"casa: {house}, somando {sum(house)}")
        loop()
    else:
        mais_carta = input("quer pedir novamente? s/n : ")
        if mais_carta.lower() == "s":
            pedir_carta()
        else:
            finalizar()



def blackjack():
    hand.clear()
    house.clear()
    hand.extend([draw_hand(), draw_hand()])
    house.append(draw_hand())
    print(f"sua mão: {hand} , somando {sum(hand)}")
    print(f"casa: {house}, total {sum(house)}")
    draw = input("quer pedir mais cartas? s/n : ").lower()
    if draw == "s":
        pedir_carta()
    else :
        finalizar()



def loop():
    inicio = input("quer jogar blackjack ? s/n : ").lower()
    if inicio == "s":
        print("\n" * 20)
        blackjack()


loop()
