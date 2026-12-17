"""
In this chapter, we used the dictionary value {'h1': 'bK', 'c6': 'wQ', 'g2': 'bB', 'h5': 'bQ', 'e3': 'wK'} to represent a chessboard. 
Write a function named isValidChessBoard() that takes a dictionary argument and returns True or False depending on whether the board is valid.

A valid board will have exactly one black king and exactly one white king. Each player can have at most 16 pieces, of which only eight can be pawns, and all pieces must be on a valid square from '1a' to '8h'. 
That is, a piece can’t be on square '9z'. The piece names should begin with either a 'w' or a 'b' to represent white or black, followed by 'pawn', 'knight', 'bishop', 'rook', 'queen', or 'king'. 
This function should detect when a bug has resulted in an improper chessboard. (This isn’t an exhaustive list of requirements, but it is close enough for this exercise.)
"""

def isValidChessBoard(board):
    # Check for exactly one black king and one white king
    black_king_count = sum(1 for piece in board.values() if piece == 'bK')
    white_king_count = sum(1 for piece in board.values() if piece == 'wK')
    
    if black_king_count != 1 or white_king_count != 1:
        return False
    
    # Check for at most 16 pieces per player and at most 8 pawns
    black_pieces = [piece for piece in board.values() if piece.startswith('b')]
    white_pieces = [piece for piece in board.values() if piece.startswith('w')]
    
    if len(black_pieces) > 16 or len(white_pieces) > 16:
        return False
    
    if sum(1 for piece in black_pieces if piece == 'bP') > 8:
        return False
    
    if sum(1 for piece in white_pieces if piece == 'wP') > 8:
        return False
    
    # Check that all pieces are on valid squares
    valid_squares = {f"{x}{y}" for x in 'abcdefgh' for y in '12345678'}
    
    for square in board.keys():
        if square not in valid_squares:
            return False
    
    return True
    