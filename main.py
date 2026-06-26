clear = "\033[2J\033[H"
bold = "\033[1"
black = "\033[30m"
red = "\033[31m"
green = "\033[32m"
yellow = "\033[33m"
blue = "\033[34m"
magenta = "\033[35m"
cyan = "\033[36m"
white = "\033[37m"
reset = "\033[0m"

turn = True
board = [" "] * 9
drawing_board = [1, 2, 3, 4, 5, 6, 7, 8, 9]

def clear_terminal():
    print(clear, end="")
    print(f"{red}Tic Tac Toe{reset}")
    print()
    print_board(drawing_board)

def print_board(board):
    print(f" {board[0]} | {board[1]} | {board[2]}\n---+---+---\n {board[3]} | {board[4]} | {board[5]}\n---+---+---\n {board[6]} | {board[7]} | {board[8]}")
    print(f"Turn : O" if turn else f"Turn : X")

def win_state(board):
    for i in range(3):
        x = i * 3
        if board[x] == board[x + 1] == board[x + 2] and board[x] != " ":
            if board[x] == "X":return "AI"
            else:return "Human"

    for i in range(3):
        if board[i] == board[i + 3] == board[i + 6] and board[i] != " ":
            if board[i] == "X":return "AI"
            else:return "Human"
            
    if board[0] == board[4] == board[8] and board[4] != " ":
        if board[4] == "X":return "AI"
        else:return "Human"
        
    if board[2] == board[4] == board[6] and board[4] != " ":
        if board[4] == "X":return "AI"
        else:return "Human"
    
    if " " not in board:
        return "Draw"
    else:
        return None

def move_generator(board):
    empty_slots = [i for i in range(len(board)) if board[i] == " "]
    val = []

    for i in empty_slots:
        board[i] = "X"
        val.append(Minimax(board, False))
        board[i] = " "

    print(empty_slots, val)

    return empty_slots[val.index(max(val))]

def Minimax(board, is_ai_turn):
    winner = win_state(board)
    if winner == "AI":      return 100
    if winner == "Human":   return -100
    if winner == "Draw":    return 0
    
    empty_slots = [i for i in range(len(board)) if board[i] == " "]
    val = []

    if is_ai_turn:
        for i in empty_slots:
            board[i] = "X"
            val.append(Minimax(board, False))
            board[i] = " "
        return max(val)
    
    if not is_ai_turn:
        for i in empty_slots:
            board[i] = "O"
            val.append(Minimax(board, True))
            board[i] = " "
        return min(val)

clear_terminal()
drawing_board = [" "] * 9

while True:
    winner = win_state(board)
    if winner == "Draw":print("Its a draw!")
    elif winner != None:print(f"Winner : {winner}")
    
    if winner == "Draw" or winner != None:
        play = input("Play (Y/n): ")
        if play == "Y":
            board = [" "] * 9 
            drawing_board = [" "] * 9
        elif play == "n":break
        else:continue

    if turn:
        place = input("Enter the place: ")
        if place.isdigit():
            place = int(place) - 1
            if 0 <= place <= 8:
                if board[place] == " ":
                    board[place] = f"O"
                    drawing_board[place] = f"{cyan}O{reset}"
                    turn = not turn
                else:
                    clear_terminal()
                    print("Enter empty space!")
                    continue
            else:
                clear_terminal()
                print("Enter within range!")
                continue
        else:
            clear_terminal()
            print("Enter a number!")
            continue
    else:
        place = move_generator(board)
        board[place] = "X"
        drawing_board[place] = f"{magenta}X{reset}"
        turn = not turn

    clear_terminal()