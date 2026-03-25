import random

class GameRounds:
    def __init__(self, player_cards, pc_cards):
        self.player_cards = player_cards
        self.pc_cards = pc_cards
        self.player_wins = []
        self.pc_wins = []

    def play_round(self):
        while self.player_cards and self.pc_cards:
            p_card = self.player_cards.pop(0)
            pc_card = self.pc_cards.pop(0)

            if p_card[0] > pc_card[0]:  # Compare values
                self.player_wins.extend([p_card, pc_card])
            elif p_card[0] < pc_card[0]:
                self.pc_wins.extend([p_card, pc_card])
            else:
                self.war(p_card, pc_card)  # War mode

    def war(self, p_card, pc_card):
        if len(self.player_cards) < 4 or len(self.pc_cards) < 4:
            return  # If either player doesn't have enough cards, end war

        war_pile = [p_card, pc_card]
        for _ in range(3):  # 3 face-down cards
            war_pile.append(self.player_cards.pop(0))
            war_pile.append(self.pc_cards.pop(0))

        p_war_card = self.player_cards.pop(0)
        pc_war_card = self.pc_cards.pop(0)

        if p_war_card[0] > pc_war_card[0]:
            self.player_wins.extend(war_pile + [p_war_card, pc_war_card])
        elif p_war_card[0] < pc_war_card[0]:
            self.pc_wins.extend(war_pile + [p_war_card, pc_war_card])
        else:
            self.war(p_war_card, pc_war_card)  # Continue war
