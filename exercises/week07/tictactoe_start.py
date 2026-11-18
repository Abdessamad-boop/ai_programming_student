"""
Oefening: TicTacToe met Minimax & Alpha-Beta
==============================================
"""
import copy
import random

class TicTacToe:
    def __init__(self):
        self.board = [[' ' for _ in range(3)] for _ in range(3)]

    def possible_moves(self):
        """Geef lijst van (rij, kolom)-tupels van lege velden."""
        return [(r, c) for r in range(3) for c in range(3) if self.board[r][c] == ' ']

    def is_valid_move(self, x, y):
        return 0 <= x < 3 and 0 <= y < 3 and self.board[x][y] == ' '

    def make_move(self, x, y, player):
        self.board[x][y] = player

    def undo_move(self, x, y):
        self.board[x][y] = ' '

    def check_winner(self):
        # Controleer rijen en kolommen
        for i in range(3):
            if self.board[i][0] == self.board[i][1] == self.board[i][2] != ' ':
                return self.board[i][0]
            if self.board[0][i] == self.board[1][i] == self.board[2][i] != ' ':
                return self.board[0][i]
        
        # Controleer diagonalen
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != ' ':
            return self.board[0][0]
        if self.board[0][2] == self.board[1][1] == self.board[2][0] != ' ':
            return self.board[0][2]
            
        return None

    def is_draw(self):
        return len(self.possible_moves()) == 0 and not self.check_winner()

    def minimax(self, depth, is_maximizing, alpha=None, beta=None, max_depth=None):
        # Initialiseer alpha en beta bij de eerste aanroep
        if alpha is None: alpha = -float('inf')
        if beta is None: beta = float('inf')

        # 1. Terminals checken
        winner = self.check_winner()
        if winner == 'X': return 1
        if winner == 'O': return -1
        if self.is_draw(): return 0

        # 2. Depth limit check (Evaluatie functie voor niet-terminale states)
        if max_depth is not None and depth >= max_depth:
            return 0

        if is_maximizing:
            # Bepaal of de computer in DEZE simulatie-beurt optimaal of willekeurig speelt.
            # (depth 0 is huidige optimale zet, depth 1 is speler, depth 2 is volgende (willekeurige) zet computer...)
            is_random_turn = (depth % 4 == 2)

            if is_random_turn:
                # Kans-node (Expectiminimax): bereken het gemiddelde van alle mogelijke moves
                scores = []
                for zet in self.possible_moves():
                    self.make_move(*zet, 'X')
                    scores.append(self.minimax(depth+1, False, alpha, beta, max_depth))
                    self.undo_move(*zet)
                return sum(scores) / len(scores) if scores else 0
            else:
                # Maximizing-node (Optimale beurt computer) met Alpha-Beta pruning
                best = -float('inf')
                for zet in self.possible_moves():
                    self.make_move(*zet, 'X')
                    best = max(best, self.minimax(depth+1, False, alpha, beta, max_depth))
                    self.undo_move(*zet)
                    
                    alpha = max(alpha, best)
                    if beta <= alpha:
                        break  # Pruning
                return best
        else:
            # Minimizing-node (Beurt van speler 'O') met Alpha-Beta pruning
            best = float('inf')
            for zet in self.possible_moves():
                self.make_move(*zet, 'O')
                best = min(best, self.minimax(depth+1, True, alpha, beta, max_depth))
                self.undo_move(*zet)
                
                beta = min(beta, best)
                if beta <= alpha:
                    break  # Pruning
            return best

    def find_best_move(self, max_depth=9):
        best_score = -float('inf')
        best_move = None
        alpha = -float('inf')
        beta = float('inf')
        
        for zet in self.possible_moves():
            self.make_move(*zet, 'X')
            score = self.minimax(1, False, alpha, beta, max_depth)
            self.undo_move(*zet)
            
            if score > best_score:
                best_score = score
                best_move = zet
                
            alpha = max(alpha, best_score)
                
        return best_move

    def print_board(self):
        horizontal_line = "+---+---+---+"
        print(horizontal_line)
        for row in self.board:
            print("| {} | {} | {} |".format(row[0], row[1], row[2]))
            print(horizontal_line)

    def play(self):
        print("Welkom bij TicTacToe! Jij bent 'O', de Computer is 'X'.")
        self.print_board()
        
        # De computer begint met een optimale beurt
        computer_optimal = True
        
        while not self.check_winner() and not self.is_draw():
            # Beurt Computer ('X')
            print("\nComputer ('X') is aan het nadenken...")
            
            if computer_optimal:
                print("(De computer zoekt de ideale zet...)")
                # We stellen een max_depth in (bijvoorbeeld 6)
                beste_zet = self.find_best_move(max_depth=6) 
            else:
                print("(De computer kiest nu blind/willekeurig...)")
                moves = self.possible_moves()
                random.shuffle(moves)  # Haspel de lijst door elkaar
                beste_zet = moves[0]   # Kies de eerste willekeurige
                
            if beste_zet:
                self.make_move(*beste_zet, 'X')
            self.print_board()
            
            # Wissel van modus voor de VOLGENDE beurt van de computer
            computer_optimal = not computer_optimal
            
            if self.check_winner() or self.is_draw():
                break
                
            # Beurt Speler ('O')
            geldige_invoer = False
            while not geldige_invoer:
                keuze = input("\nJouw beurt! Geef rij en kolom met een spatie (bijv: 0 1): ")
                try:
                    r, c = map(int, keuze.split())
                    if self.is_valid_move(r, c):
                        self.make_move(r, c, 'O')
                        geldige_invoer = True
                    else:
                        print("Ongeldige zet. Vakje is bezet of buiten het bord.")
                except ValueError:
                    print("Invoerfout: Zorg dat je twee getallen ingeeft gescheiden door een spatie.")
            
            self.print_board()

        # Einde van het spel
        winnaar = self.check_winner()
        print("\n--- SPEL AFGELOPEN ---")
        if winnaar:
            if winnaar == 'O':
                print("GEFELICITEERD! JIJ ('O') HEEFT GEWONNEN! 🎉")
            else:
                print("COMPUTER ('X') HEEFT GEWONNEN!")
        else:
            print("GELIJKSPEL!")

if __name__ == "__main__":
    game = TicTacToe()
    game.play()