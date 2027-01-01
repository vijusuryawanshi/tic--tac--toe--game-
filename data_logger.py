import csv
import os

def save_game(board, result):
    file_path = "data/game_history.csv"
    file_exists = os.path.isfile(file_path)

    with open(file_path, "a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Board_State", "Result"])
        writer.writerow([board, result])
