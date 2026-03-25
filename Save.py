import datetime
import random

def generate_filename():
    """Generate a unique filename with date, time, and a random number."""
    now = datetime.datetime.now()
    random_number = random.randint(1000, 9999)
    filename = f"{now.strftime('%Y%m%d_%H-%M')}_{random_number}.txt"
    return filename

def save_round(file, round_number, human_card, pc_card, winner):
    """Save each round to the text file as it happens."""
    file.write(f"{round_number}: {human_card} vs {pc_card} - {winner}\n")
    file.flush()  # Ensures immediate writing to the file

def save_war(file, war_count):
    """Save war event to the file."""
    file.write(f"WAR {war_count} occurred!\n")
    file.flush()

def save_final_results(file, human_count, pc_count, war_count, winner):
    """Save the final results after the game ends."""
    file.write("\nFinal Results:\n")
    file.write(f"PC card count: {pc_count}\n")
    file.write(f"Human card count: {human_count}\n")
    file.write(f"War count: {war_count}\n")
    file.write(f"{winner} won the game!\n")
    file.close()  # Close file after saving results
