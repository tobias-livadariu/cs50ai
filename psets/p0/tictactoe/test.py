from tictactoe import X, O, EMPTY, minimax

def main():
    print("Seeing how minimax handles:")
    print("X O O")
    print("_ X X")
    print("_ _ _")
    print(minimax(
        [
            [X, O, O],
            [EMPTY, X, X],
            [EMPTY, EMPTY, EMPTY]
        ]
    ))

if __name__ == "__main__":
    main()