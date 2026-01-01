from flask import Flask, render_template, request, send_from_directory
import json
from logic_bingo import Board, Card

board = Board()
app = Flask(__name__)
with open("gamemodes.json","r",encoding="utf-8") as f:
    GAME_MODES = json.load(f)

@app.route('/', methods=['GET','POST'])
def select_mode():
    return render_template(
        "index.html",
        game_modes=GAME_MODES
    )

@app.route("/modo/<mode>")
def tablero(mode):
    if mode == "Esquinas":
        board.balls = board.fill_board(i_=False, n=False,g=False) 
    elif mode =="Letra B":
        board.balls = board.fill_board(i_=False, n=False,g=False,o = False) 
    elif mode =="Letra I":
        board.balls = board.fill_board(b = False, i_= True, n=False,g=False,o = False) 
    elif mode =="Letra N":
        board.balls = board.fill_board(i_=False, b=False,g=False,o = False) 
    elif mode =="Letra G":
        board.balls = board.fill_board(i_=False, n=False,b=False,o = False) 
    elif mode =="Letra O":
        board.balls = board.fill_board(i_=False, n=False,g=False,b = False) 
    else:
        board.balls = board.fill_board()
    return render_template(
        "modo.html",
        mode=mode,
        pattern=GAME_MODES[mode]
    )
@app.route("/draw")
def draw():
    ball = board.draw_ball()
    return {
        "current": ball,
        "drawn": board.get_drawn()
    }
    
@app.route("/carton")
def carton():
    bingo = Card()
    return render_template("carton.html", board=bingo.board)

app.run(debug=True)

# COMANDO PARA EXPONERLO A INTERNET
# cloudflared tunnel --url http://localhost:5000

