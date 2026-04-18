import sys

squaresDict = {1:(0, 0), 2:(0, 1), 3:(0, 2),
               4:(1, 0), 5:(1, 1), 6:(1, 2),
               7:(2, 0), 8:(2, 1), 9:(2, 2)}

welc = "\n                 Welcome to:"
hdr = ("\n _________.-----------------------._________\n"
      "|\\        | Ultimate  Tic-Tac-Toe |        /|\n"
      "| \\---------------------------------------/ |\n"
      "| |  ")
hb  = "  | |\n| | ---|---|---||---|---|---||---|---|--- | |\n| |  "
dhb = "  | |\n| | ===========||===========||=========== | |\n| |  "
hb1 = "  | |\n| | ---1---|---||---2---|---||---3---|--- | |\n| |  "
hb4 = "  | |\n| | ---4---|---||---5---|---||---6---|--- | |\n| |  "
hb7 = "  | |\n| | ---7---|---||---8---|---||---9---|--- | |\n| |  "
sp1 = " | "
sp2 = " || "
ft = ("  | |\n"
      "| /---------------------------------------\\ |\n"
      "|/_________________________________________\\|\n")

class board:
    '''class to represent a Tic-Tac-Toe game'''

    def __init__(self, squaretype):
        '''game(squaretype) -> game'''
        self.winstate = "none"
        self.position = [
            [squaretype, squaretype, squaretype],
            [squaretype, squaretype, squaretype],
            [squaretype, squaretype, squaretype]
        ]

    def check_win(self, player):
        three = [player, player, player]

        rows = self.position

        cols = [
            [self.position[r][0] for r in range(3)],
            [self.position[r][1] for r in range(3)],
            [self.position[r][2] for r in range(3)]
        ]

        diags = [
            [self.position[0][0], self.position[1][1], self.position[2][2]],
            [self.position[2][0], self.position[1][1], self.position[0][2]]
        ]

        for row in rows:
            if row == three:
                return player

        for col in cols:
            if col == three:
                return player

        for diag in diags:
            if diag == three:
                return player

        if all(cell != " " for row in self.position for cell in row):
            return "full"

        return "none"

    def move(self, player, current_board):
        while True:
            raw = input(f"It is {player}'s turn. You are on board {current_board}.\n"
                         "Where would you like to play? ")
            
            if check_quit(raw):
                continue

            try:
                square = int(raw)
            except ValueError:
                print("\nPlease enter a valid move from 1 to 9.")
                continue

            if square not in range(1, 10):
                print("\nPlease enter a valid move from 1 to 9.")
                continue

            row, col = squaresDict[square]

            if self.position[row][col] != " ":
                print("\nThat square is already taken.\n")
                continue

            self.position[row][col] = player
            self.winstate = self.check_win(player)
            return square

class game:
    '''represents a game of UlTic'''

    def __init__(self):
        self.board = [
            [board(" "), board(" "), board(" ")],
            [board(" "), board(" "), board(" ")],
            [board(" "), board(" "), board(" ")]
        ]
        self.player = "X"
        self.moves = 0
        self.build(True)
        self.current = self.get_valid_board("What board would you like to start on? ")
        self.winstate = "none"

    def turn(self):
        # Check if forced board is playable
        if not self.board_is_playable(self.current):
            print(f"Board {self.current} is unavailable, so {self.player} can go anywhere.")
            self.current = self.get_valid_board("Choose any board (1-9): ")

        row, col = squaresDict[self.current]

        self.current = self.board[row][col].move(self.player, self.current)

        self.moves += 1
        self.winstate = self.check_result(self.player)

        self.player = "O" if self.player == "X" else "X"

    def check_result(self, player):
        three = [player, player, player]

        rows = [
            [b.winstate for b in self.board[0]],
            [b.winstate for b in self.board[1]],
            [b.winstate for b in self.board[2]]
        ]

        for row in rows:
            if row == three:
                return player

        cols = [
            [self.board[r][0].winstate for r in range(3)],
            [self.board[r][1].winstate for r in range(3)],
            [self.board[r][2].winstate for r in range(3)]
        ]

        for col in cols:
            if col == three:
                return player

        diags = [
            [self.board[0][0].winstate,
            self.board[1][1].winstate,
            self.board[2][2].winstate],
            [self.board[2][0].winstate,
            self.board[1][1].winstate,
            self.board[0][2].winstate]
        ]

        for diag in diags:
            if diag == three:
                return player

        all_boards = [b for row in self.board for b in row]

        if all(b.winstate != "none" for b in all_boards):
            xwins = sum(1 for b in all_boards if b.winstate == "X")
            owins = sum(1 for b in all_boards if b.winstate == "O")

            if xwins > owins:
                return "X"
            elif owins > xwins:
                return "O"
            else:
                return "tie"

        return "none"
            

    def get_valid_board(self, prompt):
        while True:
            raw = input(prompt)

            if check_quit(raw):
                continue

            try:
                board_num = int(raw)
            except ValueError:
                print("Please enter an integer from 1 to 9.")
                continue

            if board_num not in range(1, 10):
                print("Board must be between 1 and 9.")
                continue

            row, col = squaresDict[board_num]

            if self.board[row][col].winstate != "none":
                print("That board is already finished.")
                continue

            return board_num

    def board_is_playable(self, board_num):
        row, col = squaresDict[board_num]
        return self.board[row][col].winstate == "none"

    def build(self, first):
        if first: 
            print(welc, end = "")
        else:
            print(f"\nMoves: {self.moves}\nCurrent player: {self.player}\nCurrent board: {self.current}", end = "")

        print(hdr, end = "")

        for i in range(3):
            for j in range(3):
                for k in range(3):
                    for ii in range(3):
                        print(self.board[i][k].position[j][ii], end = "")
                        if ii >= 2:
                            break
                        print(sp1, end = "")
                    if k >= 2:
                        break
                    print(sp2, end = "")
                if j == 0:
                    if   i == 0:
                        print(hb1, end = "")
                    elif i == 1:
                        print(hb4, end = "")
                    elif i == 2:
                        print(hb7, end = "")
                elif j == 1:
                    print(hb, end = "")
                else:
                    break
            if i >= 2:
                break
            
            print(dhb, end = "")
        
        print(ft)

        if first:
            print("You can exit UlTic at any time by typing \"q\".\n\nX starts.\n")

def check_quit(raw):
    if raw == "q":
        conf = input("\nConfirm quit by typing \"q\" again: ")

        if conf == "q":
            print("Thank you for playing! Goodbye for now.")
            sys.exit()
        else:
           print("\nQuit aborted. Resuming game.")
           return True
    
    return False
            
def frame():
    mygame = game()

    while mygame.winstate == "none":
        mygame.turn()
        mygame.build(False)

    if mygame.winstate == "X" or mygame.winstate == "O":
        print(f"\nCongratulations {mygame.winstate}, you won this game of\nUltimate Tic-Tac-Toe in {mygame.moves} moves!")
    else:
        print(f"\nWell, I'll be.\n\nIt seems you have managed to tie this game of\nUltimate Tic-Tac-Toe in {mygame.moves} moves! Impressive.\n")

while True:
    frame()
    raw = input("Would you like to play again?\nIf so, type \"y\". \n")

    if raw != "y":
        print("\nThank you for playing! Goodbye for now.\n")
        sys.exit()