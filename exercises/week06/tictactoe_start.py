"""
Oefening: TicTacToe met Minimax & Alpha-Beta
==============================================
"""
import copy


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
        if self.check_winner() == 'X': return 1
        if self.check_winner() == 'O': return -1
        if self.is_draw(): return 0

        if is_maximizing:
            best = -float('inf')
            for zet in self.possible_moves():
                self.make_move(*zet, 'X')
                best = max(best, self.minimax(depth+1, False))
                self.undo_move(*zet)
            return best
        else:
            best = float('inf')
            for zet in self.possible_moves():
                self.make_move(*zet, 'O')
                best = min(best, self.minimax(depth+1, True))
                self.undo_move(*zet)
            return best

    def find_best_move(self):
        best_score = -float('inf')
        best_move = None
        
        # Probeer elke mogelijke eerste zet
        for zet in self.possible_moves():
            self.make_move(*zet, 'X')
            # Bereken wat deze zet oplevert via minimax (nu is 'O' aan zet, dus False)
            score = self.minimax(0, False, -float('inf'), float('inf'), max_depth=9)
            self.undo_move(*zet)
            
            # Als deze zet beter is dan wat we hadden, bewaar we hem
            if score > best_score:
                best_score = score
                best_move = zet
                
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
        
        while not self.check_winner() and not self.is_draw():
            # Beurt Computer ('X')
            print("\nComputer ('X') is aan het nadenken...")
            beste_zet = self.find_best_move()
            if beste_zet:
                self.make_move(*beste_zet, 'X')
            self.print_board()
            
            if self.check_winner() or self.is_draw():
                break
                
            # Beurt Speler ('O') - Versimpelde versie!
            keuze = input("\nJouw beurt! Geef rij en kolom met een spatie (bijv: 0 1): ")
            r, c = map(int, keuze.split())
            self.make_move(r, c, 'O')
            
            self.print_board()

        # Einde van het spel
        winnaar = self.check_winner()
        print("\n--- SPEL AFGELOPEN ---")
        if winnaar:
            print(f"{winnaar} HEEFT GEWONNEN!")
        else:
            print("GELIJKSPEL!")


if __name__ == "__main__":
    game = TicTacToe()
    game.play()