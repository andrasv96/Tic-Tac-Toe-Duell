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

def check_for_winner(board, round=None):
    winning_marker = None

    for row in range(3):
        if board[row][0] != "_" and board[row][0] == board[row][1] == board[row][2]:
            winning_marker = board[row][0]
            print("We have a winner in the rows!")
            break

    if winning_marker is None:
        for col in range(3):
            if board[0][col] != "_" and board[0][col] == board[1][col] == board[2][col]:
                winning_marker = board[0][col]
                print("We have a winner in the columns!")
                break

    if winning_marker is None:
        if board[1][1] != "_" and (
            board[0][0] == board[1][1] == board[2][2]
            or board[2][0] == board[1][1] == board[0][2]
        ):
            winning_marker = board[1][1]
            print("We have a winner in the diagonals!")

    if winning_marker == "x":
        return "x has won!", True
    if winning_marker == "o":
        return "o has won!", True
    if all(board[row][column] != "_" for row in range(3) for column in range(3)):
        return "It's a draw!", True
    return None, False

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
            if finished:
                print(check_result)
