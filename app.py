from flask import Flask, render_template, request
from game_ai import ai_move, check_winner
from data_logger import save_game

app = Flask(__name__)

board = [""] * 9

@app.route("/", methods=["GET", "POST"])
def index():
    global board
    result = ""

    if request.method == "POST":
        move = int(request.form["cell"])

        if board[move] == "":
            board[move] = "X"   # USER MOVE

            if not check_winner(board) and "" in board:
                ai = ai_move(board)
                board[ai] = "O"  # AI MOVE

        winner = check_winner(board)
        if winner:
            result = winner
            save_game(board, winner)
            board = [""] * 9   # RESET AFTER WIN

    return render_template("index.html", board=board, result=result)

if __name__ == "__main__":
    app.run(debug=True)
