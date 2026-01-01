from random import randint, shuffle, sample


class Board:
    def __init__(self):
        self.balls = []
        
        self.drawn = []
        self.current = None
    
    def fill_board(self, b = True, i_ = True, n = True, g = True, o = True):
        balls =[]
        for i in range(1,76): 
            if bool(b) == True and i < 16 and i >= 1: 
                balls.append(i)
            elif bool(i_) == True and i >= 16 and i < 31:
                balls.append(i)
            elif bool(n) == True and i >= 31 and i < 46:
                balls.append(i)
            elif bool(g) == True and i >= 46 and i < 61:
                balls.append(i)
            elif bool(o) == True and i >= 61 and i < 76:
                balls.append(i)
        return balls

    
    def draw_ball(self):
        if not self.balls:
            return None
        shuffle(self.balls)
        self.current = self.balls.pop(0)
        self.drawn.append(self.current)
        return self.current
    
    def get_drawn(self):
        return self.drawn

    def get_current(self):
        return self.current

    def reset(self):
        self.__init__()
        
        
    def show_board(self):
        return self.balls

class Card:
    def __init__(self):
        self.board = self.fill_board()

    def fill_board(self):
        board = []

        # Rangos por columna
        ranges = {
            "B": range(1, 16),
            "I": range(16, 31),
            "N": range(31, 46),
            "G": range(46, 61),
            "O": range(61, 76),
        }

        # Generar columnas
        columns = {}
        for letter, r in ranges.items():
            columns[letter] = sample(list(r), 5)

        # FREE en el centro
        columns["N"][2] = "SSG"

        # Convertir columnas a filas
        for i in range(5):
            row = [
                columns["B"][i],
                columns["I"][i],
                columns["N"][i],
                columns["G"][i],
                columns["O"][i],
            ]
            board.append(row)

        return board

        
        

