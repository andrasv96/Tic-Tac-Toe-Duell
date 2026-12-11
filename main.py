def create_board():
    board = []
    for i in range(3):
        row = ["_", "_", "_"]
        board.append(row)
    return board

def print_board(board):
    for i in range(3):
        print(board[i])

def select_marker(round):
    if (round % 2) == 0:
        marker = "x"
    elif (round % 2) == 1:
        marker = "o"
    print(f"Round of Player {marker}")
    return marker

def select_field():
    valid = False
    while not valid:
        try:
            selected_row = int(input("Please select a row (0-2): "))
            selected_column = int(input("Please select a column (0-2): "))
            if selected_row in range(3) and selected_column in range(3):
                valid = True
            else:
                print("Invalid selection. Please choose values between 0 and 2.")
        except ValueError:
            print("Invalid input. Please enter numeric values.")
    print(f"Row {selected_row} and Column {selected_column} selected")
    return (selected_row, selected_column)

def check_if_field_is_empty(field,board):
    row, column = field
    if board[row][column] != "_":
        print("Please select other field")
        return False
    else:
        print("Selected field is empty.")
        return True

def place_marker(field,marker,board):
    row, column = field
    board[row][column] = marker
    return board

def check_for_winner(board,round):
    result = None
    finished = False
    winning_marker = None
    # Check columns for a winner
    for col in range(3):
        if (board[0][col] == board[1][col]) and (board[1][col] == board[2][col]):
            if board[2][col] != "_":
                print("We have a winner in the columns!")
                finished = True
                winning_marker = board[2][col]

    # Check rows for a winner
    for row in range(3):
        if (board[row][0] == board[row][1]) and (board[row][1] == board[row][2]):
            if board[row][2] != "_":
                print("We have a winner in the rows!")
                finished = True
                winning_marker = board[row][2]

    # Check diagonals for a winner
    if (board[0][0] == board[1][1]) and (board[1][1] == board[2][2]):
        if board[0][0] != "_":
            print("We have a winner in the diagonals!")
            finished = True
            winning_marker = board[0][0]
    elif (board[2][0] == board[1][1]) and (board[1][1] == board[0][2]):
        if board[2][0] != "_":
            print("We have a winner in the diagonals!")
            finished = True
            winning_marker = board[2][0]

    if round == 8 and not finished:
        winning_marker = "="
        finished = True
    if winning_marker == "x":
        result = "x has won!"
    elif winning_marker == "o":
        result = "o has won!"
    elif winning_marker == "=":
        result = "It's a draw!"

    return result, finished

if __name__ == "__main__":
    board = create_board()
    print_board(board)
    round = 0
    finished = False
    while not finished:
        current_marker = select_marker(round)
        selected_field = select_field()
        try:
            is_empty = check_if_field_is_empty(selected_field,board)
        except IndexError:
            print("Invalid field selection. Please try again.")
            continue
        else:
            while not is_empty:
                selected_field = select_field()
                is_empty = check_if_field_is_empty(selected_field,board)
            board = place_marker(selected_field, current_marker, board)
            print("Current board state:")
            print_board(board)
            check_result, finished = check_for_winner(board, round)
            round += 1
