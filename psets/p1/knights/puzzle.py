from logic import *
from enum import Enum

AKnight = Symbol("A is a Knight")
AKnave = Symbol("A is a Knave")

BKnight = Symbol("B is a Knight")
BKnave = Symbol("B is a Knave")

CKnight = Symbol("C is a Knight")
CKnave = Symbol("C is a Knave")


def xor(a, b):
    # Function to make xor easier to type out
    return And(Or(a, b), Not(And(a, b)))


class Speaker(Enum):
    # Small enum to make resolving speakers easier
    A = 1
    B = 2
    C = 3


def resolve(speaker):
    # Small enum to make resolving speakers easier
    match speaker:
        case Speaker.A:
            return AKnight, AKnave
        case Speaker.B:
            return BKnight, BKnave
        case Speaker.C:
            return CKnight, CKnave


def said(sentence, speaker):
    # Function to represent what it means if someone said something
    XKnight, XKnave = resolve(speaker)
    return And(
        Implication(sentence, XKnight),
        Implication(Not(sentence), XKnave)
    )


# Some universal invarients based on the overarching problem
invarients = And(
    xor(AKnight, AKnave),
    xor(BKnight, BKnave),
    xor(CKnight, CKnave)
)

# Puzzle 0
# A says "I am both a knight and a knave."
knowledge0 = And(
    invarients,
    said(And(AKnight, AKnave), Speaker.A)
)

# Puzzle 1
# A says "We are both knaves."
# B says nothing.
knowledge1 = And(
    invarients,
    said(And(AKnave, BKnave), Speaker.A)
)

# Puzzle 2
# A says "We are the same kind."
# B says "We are of different kinds."
knowledge2 = And(
    invarients,
    said(Or(And(AKnight, BKnight), And(AKnave, BKnave)), Speaker.A),
    said(Or(And(AKnight, BKnave), And(AKnave, BKnight)), Speaker.B)
)

ASaidAKnave = Symbol("A said they are a knave")
# Puzzle 3
# A says either "I am a knight." or "I am a knave.", but you don't know which.
# B says "A said 'I am a knave'."
# B says "C is a knave."
# C says "A is a knight."
knowledge3 = And(
    invarients,
    Implication(ASaidAKnave, said(AKnave, Speaker.A)),
    Implication(Not(ASaidAKnave), said(AKnight, Speaker.A)),
    said(ASaidAKnave, Speaker.B),
    said(CKnave, Speaker.B),
    said(AKnight, Speaker.C)
)


def main():
    symbols = [AKnight, AKnave, BKnight, BKnave, CKnight, CKnave]
    puzzles = [
        ("Puzzle 0", knowledge0),
        ("Puzzle 1", knowledge1),
        ("Puzzle 2", knowledge2),
        ("Puzzle 3", knowledge3)
    ]
    for puzzle, knowledge in puzzles:
        print(puzzle)
        if len(knowledge.conjuncts) == 0:
            print("    Not yet implemented.")
        else:
            for symbol in symbols:
                if model_check(knowledge, symbol):
                    print(f"    {symbol}")


if __name__ == "__main__":
    main()
