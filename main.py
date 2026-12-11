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

def check_for_winner():
    pass  # Placeholder for the check_for_winner function implementation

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
def create_board():
    pass  # Placeholder for the create_board function implementation

def print_board(board):
    pass  # Placeholder for the print_board function implementation

def select_marker(round):
    pass  # Placeholder for the select_marker function implementation

def select_field():
    pass  # Placeholder for the select_field function implementation

def check_if_field_is_empty():
    pass  # Placeholder for the check_if_field_is_empty function implementation

def place_marker():
    pass  # Placeholder for the place_marker function implementation

def check_for_winner():
    pass  # Placeholder for the check_for_winner function implementation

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