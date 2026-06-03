"""
projekt_2.py: druhý projekt do Engeto Online Python Akademie

author: Petr Svetr
email: petr.svetr@gmail.com
"""


SEPARATOR = "=" * 45


def greet_user() -> None:
    """Pozdraví uživatele a vypíše stručná pravidla hry."""
    print("Welcome to Tic Tac Toe")
    print(SEPARATOR)
    print("GAME RULES:")
    print("Each player can place one mark (or stone)")
    print("per turn on the 3x3 grid. The WINNER is")
    print("who succeeds in placing three of their")
    print("marks in a:")
    print("* horizontal,")
    print("* vertical or")
    print("* diagonal row")
    print(SEPARATOR)
    print("Let's start the game")
    print("-" * 45)


def display_board(board: list) -> None:
    """Zobrazí aktuální stav hrací plochy formátovaný pomocí textových znaků."""
   
    line = "+---+---+---+"
    print(line)
    print(f"| {board[0]} | {board[1]} | {board[2]} |")
    print(line)
    print(f"| {board[3]} | {board[4]} | {board[5]} |")
    print(line)
    print(f"| {board[6]} | {board[7]} | {board[8]} |")
    print(line)


def get_player_move(player: str, board: list) -> int:
    """
    Vyzve hráče k zadání tahu, zkontroluje validitu vstupu
    (jestli jde o číslo, zda je v rozsahu 1-9 a zda pole není obsazené).
    """
    while True:
        user_input = input(f"Player {player} | Please enter your move number: ").strip()
        
       
        if not user_input.isdigit():
            print("Invalid input! Please enter a numeric value (1-9).")
            print(SEPARATOR)
            continue
            
        move = int(user_input)
        
        
        if move < 1 or move > 9:
            print("Invalid position! Choose a number between 1 and 9.")
            print(SEPARATOR)
            continue
            
        
        index = move - 1
        
        
        if board[index] != " ":
            print("This position is already taken! Choose a different one.")
            print(SEPARATOR)
            continue
            
        return index


def check_winner(board: list, player: str) -> bool:
    """Ověří, zda aktuální hráč vytvořil výherní kombinaci (horizontálně, vertikálně či diagonálně)."""
    winning_combinations = [
        
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        
        (0, 4, 8), (2, 4, 6)
    ]
    
    for combo in winning_combinations:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] == player:
            return True
            
    return False


def is_board_full(board: list) -> bool:
    """Zkontroluje, zda na hrací desce zbývá nějaké volné pole."""
    return " " not in board


def main():
    
    board = [" "] * 9
    
    
    current_player = "o"
    
    
    greet_user()
    display_board(board)
    print(SEPARATOR)
    
    
    while True:
        
        index = get_player_move(current_player, board)
        
        board[index] = current_player
        
        print(SEPARATOR)
        display_board(board)
        print(SEPARATOR)
        
        if check_winner(board, current_player):
            print(f"Congratulations, the player {current_player} WON!")
            print(SEPARATOR)
            break
            
        if is_board_full(board):
            print("It's a draw! The board is full.")
            print(SEPARATOR)
            break
            
        
        current_player = "x" if current_player == "o" else "o"


if __name__ == "__main__":
    main()