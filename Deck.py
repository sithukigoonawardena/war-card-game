import random
from datetime import datetime

class Deck:
    def __init__(self):
        self.cards = self.create_deck()
    
    def create_deck(self):
        values = list(range(2, 15))  # 2-10, J(11), Q(12), K(13), A(14), Joker(15)
        suits = ['♥', '♦', '♣', '♠']
        deck = [(v, s) for v in values[:-1] for s in suits]  # Normal cards
        deck.append((15, "Joker"))  # Two Jokers
        deck.append((15, "Joker"))
        random.shuffle(deck)
        return deck

    def deal_cards(self):
        return self.cards[:27], self.cards[27:]

