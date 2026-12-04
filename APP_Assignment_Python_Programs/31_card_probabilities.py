# Find probabilities of Ace, face card, red card and black card.
cards = ["AH", "10D", "KC", "QS", "2H", "JD", "7C", "KH"]
total = len(cards)
aces = face = red = black = 0
for card in cards:
    rank = card[:-1]
    suit = card[-1]
    if rank == "A":
        aces += 1
    if rank in ["J", "Q", "K"]:
        face += 1
    if suit in ["H", "D"]:
        red += 1
    else:
        black += 1
print("P(Ace):", aces / total)
print("P(Face):", face / total)
print("P(Red):", red / total)
print("P(Black):", black / total)
categories = {"Ace": aces, "Face": face, "Red": red}
print("Most frequent category:", max(categories, key=categories.get))
