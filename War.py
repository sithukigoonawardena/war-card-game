from Deck import Deck
from Game_rounds import GameRounds
from Winner import Winner
from Save import SaveResults

# Create and shuffle deck
cards = deck.create_deck()
deck.shuffle_deck(cards)

# Distribute cards to players
human_deck, pc_deck = deck.distribute_cards(cards)

# Generate a unique file to store results
filename = save_results.generate_filename()
file = open(filename, "a")  # Open file in append mode

file.write("Game Started!\n")
file.write("=========================\n")

war_count = 0

# Play game rounds
for round_number in range(len(human_deck)):
    human_card = human_deck.pop(0)
    pc_card = pc_deck.pop(0)
    
    # Determine the winner of the round
    winner = game_rounds.compare_cards(human_card, pc_card)
    
    # Save round results to file
    save_results.save_round(file, round_number + 1, human_card, pc_card, winner)

    # Handle war situation
    if winner == "WAR":
        war_count += 1
        save_results.save_war(file, war_count)

# Determine final results
human_count = len(human_deck)
pc_count = len(pc_deck)
winner = "PC" if pc_count > human_count else "Human" if human_count > pc_count else "Tie"

# Save final game results
save_results.save_final_results(file, human_count, pc_count, war_count, winner)

print(f"Game results saved to {filename}")
