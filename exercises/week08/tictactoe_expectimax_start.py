"""
Oefening: TicTacToe met Expectimax (minimax met kanselement)
==============================================================

De computer speelt afwisselend PERFECT en WILLEKEURIG:
- zet 1: perfect, zet 2: willekeurig, zet 3: perfect, ...

Implementeer het EXPECTIMAX-algoritme. In minimax zijn er drie soorten knopen:
- MAX-knoop (X): de beste zet voor X.
- MIN-knoop (O, is_chance=False): de slechtste zet voor X.
- CHANCE-knoop (O, is_chance=True): de speler speelt willekeurig,
  dus neem het GEMIDDELDE over alle mogelijke zetten.
"""
import random


class TicTacToe:
    def __init__(self):
        self.board = [[' ' for _ in range(3)] for _ in range(3)]
        self.xTurn = True

    def make_move(self, x, y, player):
        """Plaats `player` op (x, y) als dat aan de beurt is en geldig."""
        if self.is_valid_move(x, y):
            if (self.xTurn and player == 'X') or (not self.xTurn and player == 'O'):
                self.board[x][y] = player
                self.xTurn = not self.xTurn
                return True
            print("Het is niet aan", player)
            return False
        print('Dit is geen geldige zet')
        return False

    def is_valid_move(self, x, y):
        # Check boundaries en of de cell nog leeg is
        return 0 <= x < 3 and 0 <= y < 3 and self.board[x][y] == ' '

    def print_board(self):
        horizontal_line = "+---+---+---+"
        print(horizontal_line)
        for row in self.board:
            print("| {} | {} | {} |".format(row[0], row[1], row[2]))
            print(horizontal_line)

    def evaluate(self):
        """Geef 1 als X wint, -1 als O wint, anders 0."""
        for row in self.board:
            if row.count('X') == 3:
                return 1
            if row.count('O') == 3:
                return -1
        for col in range(3):
            if [self.board[row][col] for row in range(3)].count('X') == 3:
                return 1
            if [self.board[row][col] for row in range(3)].count('O') == 3:
                return -1
        if self.board[0][0] == self.board[1][1] == self.board[2][2] == 'X' \
                or self.board[0][2] == self.board[1][1] == self.board[2][0] == 'X':
            return 1
        if self.board[0][0] == self.board[1][1] == self.board[2][2] == 'O' \
                or self.board[0][2] == self.board[1][1] == self.board[2][0] == 'O':
            return -1
        return 0

    def is_full(self):
        return all(' ' not in row for row in self.board)

    def number_empty(self):
        return sum(row.count(' ') for row in self.board)

    def copy(self):
        """Maak een diepe kopie van het spel (zonder bijwerkingen)."""
        game = TicTacToe()
        game.xTurn = self.xTurn
        for i in range(3):
            for j in range(3):
                game.board[i][j] = self.board[i][j]
        return game

    # ================== Hieronder: te implementeren ==================

    def minimax(self, depth, is_maximizing, is_chance=False,
                alpha=float('-inf'), beta=float('inf')):
        """Implementeer EXPECTIMAX.

        Args:
            depth: het aantal nog te bekijken zetten.
            is_maximizing: True op een MAX-knoop (X), False op MIN/chance.
            is_chance: True als de speler hier WILLEKEURIG kiest.
            alpha, beta: grenzen voor alpha-beta-pruning (optioneel).

        Returns:
            De verwachte score: 1 = X wint, -1 = O wint, 0 = gelijkspel.
        """
        score = self.evaluate()

        # Terminale staat of geen diepte meer over
        if score in (1, -1) or self.is_full() or depth == 0:
            return score
        empty_cells = [(r, c) for r in range(3) for c in range(3) if self.board[r][c] == ' ']
        if is_maximizing:
            # MAX-knoop: kies de beste zet voor X
            best = float('-inf')
            for r, c in empty_cells:
                sim = self.copy()
                sim.make_move(r, c, 'X')
                # We geven de beurt aan O (dus False)
                val = sim.minimax(depth - 1, False, is_chance, alpha, beta)
                best = max(best, val)
                
                # Alpha-beta pruning
                alpha = max(alpha, best)
                if beta <= alpha:
                    break
            return best
            
        elif not is_chance:
            # MIN-knoop: tegenstander speelt perfect, kies de slechtste zet voor X
            best = float('inf')
            for r, c in empty_cells:
                sim = self.copy()
                sim.make_move(r, c, 'O')
                val = sim.minimax(depth - 1, True, is_chance, alpha, beta)
                best = min(best, val)
                
                # Alpha-beta pruning
                beta = min(beta, best)
                if beta <= alpha:
                    break
            return best
            
        else:
            # CHANCE-knoop: de speler speelt willekeurig
            # We nemen het GEMIDDELDE van alle mogelijke zetten
            total = 0
            for r, c in empty_cells:
                sim = self.copy()
                sim.make_move(r, c, 'O')
                val = sim.minimax(depth - 1, True, is_chance, alpha, beta)
                total += val
                
            # Geen pruning hier! We delen het totaal door het aantal mogelijke zetten
            return total / len(empty_cells)

    def find_best_move(self):
        """Geef de beste zet voor X via expectimax."""
        best_val = float('-inf')
        best_move = None
        
        empty_cells = [(r, c) for r in range(3) for c in range(3) if self.board[r][c] == ' ']
        
        for r, c in empty_cells:
            sim = self.copy()
            sim.make_move(r, c, 'X')
            
            # We roepen minimax aan voor O. We zetten is_chance=True om de nieuwe logica te gebruiken!
            val = sim.minimax(8, False, is_chance=True)
            
            if val > best_val:
                best_val = val
                best_move = (r, c)
                
        return best_move

    def random_move(self):
        """Geef een willekeurige geldige zet (gebruik random.shuffle)."""
        empty_cells = [(r, c) for r in range(3) for c in range(3) if self.board[r][c] == ' ']
        if not empty_cells:
            return None
        random.shuffle(empty_cells)
        return empty_cells[0]
    
    def play(self):
        """Speel X (computer) tegen O (jij)."""
        print("Welkom bij TicTacToe Expectimax! Jij bent 'O', de Computer is 'X'.")
        self.print_board()
        
        # Schakelaar: de computer begint met een perfecte zet
        computer_perfect = True

        while not self.is_full() and self.evaluate() == 0:
            if self.xTurn:
                # Beurt Computer ('X')
                print("\nComputer ('X') is aan de beurt...")
                if computer_perfect:
                    print("(Computer speelt PERFECT)")
                    zet = self.find_best_move()
                else:
                    print("(Computer speelt WILLEKEURIG)")
                    zet = self.random_move()

                if zet:
                    self.make_move(zet[0], zet[1], 'X')
                
                # Wissel de speelstijl voor de volgende beurt van de computer
                computer_perfect = not computer_perfect
            else:
                # Beurt Mens ('O')
                geldige_invoer = False
                while not geldige_invoer:
                    keuze = input("\nJouw beurt (O)! Geef rij en kolom met een spatie (bijv: 0 1): ")
                    try:
                        r, c = map(int, keuze.split())
                        if self.is_valid_move(r, c):
                            self.make_move(r, c, 'O')
                            geldige_invoer = True
                        else:
                            print("Ongeldige zet. Vakje is bezet of buiten het bord.")
                    except ValueError:
                        print("Invoerfout: Zorg dat je twee getallen ingeeft (bijv. 0 1).")
            
            self.print_board()

        # Spel is afgelopen, print resultaat
        score = self.evaluate()
        print("\n--- SPEL AFGELOPEN ---")
        if score == 1:
            print("Computer ('X') heeft gewonnen!")
        elif score == -1:
            print("Gefeliciteerd, jij ('O') hebt gewonnen!")
        else:
            print("Het is gelijkspel!")


if __name__ == "__main__":
    game = TicTacToe()
    game.play()
