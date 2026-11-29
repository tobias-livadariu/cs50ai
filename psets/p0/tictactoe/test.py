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

    print("Seeing how minimax handles:")
    print("X O O")
    print("_ O X")
    print("X _ _")
    print(minimax(
        [
            [X, O, O],
            [EMPTY, O, X],
            [X, EMPTY, EMPTY]
        ]
    ))

    print("Seeing how minimax handles:")
    print("X O O")
    print("_ X O")
    print("X _ _")
    print(minimax(
        [
            [X, O, O],
            [EMPTY, X, O],
            [X, EMPTY, EMPTY]
        ]
    ))

    print("Seeing how minimax handles:")
    print("O X X")
    print("X O O")
    print("_ _ _")
    print(minimax(
        [
            [O, X, X],
            [X, O, O],
            [EMPTY, EMPTY, EMPTY]
        ]
    ))

    print("Seeing how minimax handles:")
    print("O X X")
    print("_ O O")
    print("_ _ _")
    print(minimax(
        [
            [O, X, X],
            [EMPTY, O, O],
            [EMPTY, EMPTY, EMPTY]
        ]
    ))

    print("Seeing how minimax handles:")
    print("O X X")
    print("_ X O")
    print("O _ _")
    print(minimax(
        [
            [O, X, X],
            [EMPTY, X, O],
            [O, EMPTY, EMPTY]
        ]
    ))

    print("Seeing how minimax handles:")
    print("O X X")
    print("_ O X")
    print("O _ _")
    print(minimax(
        [
            [O, X, X],
            [EMPTY, O, X],
            [O, EMPTY, EMPTY]
        ]
    ))

    print("Seeing how minimax handles:")
    print("X O O")
    print("O X X")
    print("_ _ _")
    print(minimax(
        [
            [X, O, O],
            [O, X, X],
            [EMPTY, EMPTY, EMPTY]
        ]
    ))

if __name__ == "__main__":
    main()
