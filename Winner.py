class Winner:
    def __init__(self, player_cards, pc_cards):
        self.player_cards = len(player_cards)
        self.pc_cards = len(pc_cards)

    def determine_winner(self):
        if self.player_cards > self.pc_cards:
            return "Human Wins!"
        elif self.player_cards < self.pc_cards:
            return "PC Wins!"
        else:
            return "It's a Tie!"
