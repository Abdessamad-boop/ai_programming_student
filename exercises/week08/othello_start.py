"""
Oefening: Mini Othello met Evaluatiefunctie & Minimax
=======================================================
"""
import random
import copy

class Othello:
    def __init__(self):
        self.board = [[" " for _ in range(8)] for _ in range(8)]
        self.initialize_board()
        self.player = 'X'

    def print_board(self):
        horizontal_line = "+---+---+---+---+---+---+---+---+"
        print(horizontal_line)
        for row in self.board:
            print("| {} | {} | {} | {} | {} | {} | {} | {} |".format(
                row[0], row[1], row[2], row[3], row[4], row[5], row[6], row[7]))
            print(horizontal_line)

    def initialize_board(self):
        self.board[3][3] = self.board[4][4] = "O"
        self.board[3][4] = self.board[4][3] = "X"

    def is_valid_move(self, row, col, player):
        if self.board[row][col] != " ":
            return False

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]
        for dr, dc in directions:
            r, c = row, col
            r += dr
            c += dc
            if not (0 <= r < 8) or not (0 <= c < 8):
                continue
            if self.board[r][c] == self.opponent():
                r += dr
                c += dc
                while (0 <= r < 8) and (0 <= c < 8):
                    if self.board[r][c] == " ":
                        break
                    if self.board[r][c] == player:
                        return True
                    r += dr
                    c += dc
        return False

    def opponent(self):
        return "O" if self.player == "X" else "X"

    def change_player(self):
        self.player = self.opponent()

    def make_move(self, row, col, player):
        if self.is_valid_move(row, col, player):
            directions = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]
            self.board[row][col] = player
            for dr, dc in directions:
                r, c = row, col
                r += dr
                c += dc
                while (0 <= r < 8) and (0 <= c < 8):
                    if self.board[r][c] == " ":
                        break
                    if self.board[r][c] == player:
                        while (r != row) or (c != col):
                            r -= dr
                            c -= dc
                            self.board[r][c] = player
                        break
                    r += dr
                    c += dc

    def count_pieces(self):
        x_count = sum(row.count("X") for row in self.board)
        o_count = sum(row.count("O") for row in self.board)
        return x_count, o_count

    def valid_moves(self, player):
        return [(r, c) for r in range(8) for c in range(8)
                if self.is_valid_move(r, c, player)]

    def random_move(self):
        # Haal alle geldige zetten op voor de huidige speler
        moves = self.valid_moves(self.player)
        
        # Als er geen zetten mogelijk zijn, geef niets terug
        if not moves:
            return None
            
        # Schud de lijst met mogelijke zetten
        random.shuffle(moves)
        
        # Kies de eerste zet uit de willekeurig geschudde lijst
        return moves[0]
       

    def evaluate(self, player):
        # 1. Bepaal wie de tegenstander is
        opponent = "O" if player == "X" else "X"
        
        # 2. Haal het aantal stenen op
        x_count, o_count = self.count_pieces()
        
        if player == "X":
            my_pieces = x_count
            opp_pieces = o_count
        else:
            my_pieces = o_count
            opp_pieces = x_count
            
        # Score 1: Verschil in aantal stenen
        piece_score = my_pieces - opp_pieces
        
        # 3. Bereken de mobiliteit (hoeveel keuzes heeft elke speler?)
        my_mobility = len(self.valid_moves(player))
        opp_mobility = len(self.valid_moves(opponent))
        
        # Score 2: Verschil in aantal mogelijke zetten
        mobility_score = my_mobility - opp_mobility
        
        # 4. Combineer de scores. 
        # Tip: In Othello is mobiliteit vaak belangrijker dan stenen in het begin,
        # dus we vermenigvuldigen de mobiliteit met 5 om het zwaarder te laten doorwegen.
        total_score = piece_score + (mobility_score * 5)
        
        return total_score

    def minimax(self, depth, is_maximizing, player):
        # Bepaal wiens beurt het is in deze simulatie
        opponent = "O" if player == "X" else "X"
        current_player = player if is_maximizing else opponent
        
        # Haal de geldige zetten op voor de speler die nu aan de beurt is
        moves = self.valid_moves(current_player)
        
        # Basisgeval: we hebben de maximale diepte bereikt, of er zijn geen zetten meer
        if depth == 0 or not moves:
            return self.evaluate(player)
            
        if is_maximizing:
            # MAX-knoop: Het is de beurt aan de computer. We zoeken de HOOGSTE score.
            best_score = -float('inf') # Begin met een super lage score
            for r, c in moves:
                # 1. Maak een kopie van het huidige spel
                sim_game = copy.deepcopy(self)
                # 2. Speel de zet op de kopie
                sim_game.make_move(r, c, current_player)
                
                # 3. Bereken de score van de volgende beurt (nu is de tegenstander aan de zet, dus False)
                score = sim_game.minimax(depth - 1, False, player)
                # 4. Bewaar de hoogste score
                best_score = max(best_score, score)
            return best_score
            
        else:
            # MIN-knoop: Het is de beurt aan de tegenstander. We zoeken de LAAGSTE score.
            best_score = float('inf') # Begin met een super hoge score
            for r, c in moves:
                # 1. Maak een kopie van het huidige spel
                sim_game = copy.deepcopy(self)
                # 2. Speel de zet van de tegenstander op de kopie
                sim_game.make_move(r, c, current_player)
                
                # 3. Bereken de score van de volgende beurt (nu is computer weer aan de zet, dus True)
                score = sim_game.minimax(depth - 1, True, player)
                # 4. Bewaar de laagste score (want de tegenstander wil ons de slechtste uitkomst geven)
                best_score = min(best_score, score)
            return best_score

    def best_move(self, depth=3):
        best_score = -float('inf')  # Wij (MAX) beginnen heel laag en willen omhoog
        best_move = None
        
        # Haal al onze mogelijke startzetten op
        moves = self.valid_moves(self.player)
        
        if not moves:
            return None
            
        # Overweeg elke mogelijke zet één voor één
        for r, c in moves:
            # 1. Speel de zet op een proef-bord
            sim_game = copy.deepcopy(self)
            sim_game.make_move(r, c, self.player)
            
            # 2. Vraag aan minimax: "Als ik dit doe, wat is dan de score over 3 beurten?"
            # Omdat wij net gezet hebben, is de tegenstander in de simulatie als eerste aan de beurt.
            # Daarom geven we False mee voor 'is_maximizing'.
            score = sim_game.minimax(depth - 1, False, self.player)
            
            # 3. Wij willen de hoogste score. Is deze beter dan wat we al hadden? Bewaar hem!
            if score > best_score:
                best_score = score
                best_move = (r, c)
                
        return best_move


def play():
    game = Othello()

    while True:
        game.print_board()
        x_count, o_count = game.count_pieces()
        print(f"X: {x_count}, O: {o_count}")

        if not game.valid_moves(game.player):
            print("Geen geldige zetten meer.")
            game.change_player()
            if not game.valid_moves(game.player):
                print("Game over.")
                break

        if game.player == 'X':
            # Laat de computer spelen met best_move()
            print("\nComputer ('X') is aan het nadenken...")
            zet = game.best_move(depth=3) # Je kan de depth verhogen om hem slimmer te maken!
            
            if zet:
                r, c = zet
                print(f"Computer plaatst een steen op rij {r}, kolom {c}")
                game.make_move(r, c, 'X')
                
        else:
            # Menselijke input met een loopje voor als je een fout maakt
            geldige_invoer = False
            while not geldige_invoer:
                keuze = input("\nJouw beurt (O)! Geef rij en kolom met een spatie (bijv: 2 3): ")
                try:
                    # Splits de invoer op de spatie en zet om naar getallen (integers)
                    r, c = map(int, keuze.split())
                    
                    if game.is_valid_move(r, c, 'O'):
                        game.make_move(r, c, 'O')
                        geldige_invoer = True  # We mogen uit de while-loop
                    else:
                        print("Ongeldige zet! Daar mag je geen steen plaatsen. Probeer het opnieuw.")
                except ValueError:
                    print("Invoerfout! Zorg dat je twee getallen typt met een spatie ertussen (bijv. 2 3).")

        game.change_player()


if __name__ == "__main__":
    play()