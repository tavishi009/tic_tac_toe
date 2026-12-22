from pathlib import Path
from flask import Flask, jsonify, request
from game import TicTacToe, InvalidMoveError
from ai import choose_move
FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"

# Flask will also serve our frontend files, so the page and the API
# share one origin and we avoid CORS problems.
app = Flask(__name__, static_folder=str(FRONTEND_DIR), static_url_path="")

game = TicTacToe()  # one shared game kept in memory


@app.get("/")
def index():
    return app.send_static_file("index.html")


@app.get("/api/state")
def get_state():
    return jsonify(game.to_dict())


@app.post("/api/move")
def make_move():
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or "row" not in data or "col" not in data:
        return jsonify(error="Body must be JSON with 'row' and 'col'."), 400

    try:
        game.make_move(data["row"], data["col"])
    except InvalidMoveError as e:
        return jsonify(error=str(e)), 400

    return jsonify(game.to_dict())


@app.post("/api/reset")
def reset():
    game.reset()
    return jsonify(game.to_dict())

@app.post("/api/ai-move")
def ai_move():
    if game.status != "in_progress":
        return jsonify(error="Game is already over."), 400
    row, col = choose_move(game)
    game.make_move(row, col)
    return jsonify(game.to_dict())

if __name__ == "__main__":
    app.run(debug=True)