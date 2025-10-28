import argparse

def intro():
    print("Welcome to the calculator CLI App\n\n" \
    "You just can do  Addition, Subtraction, Multiplication and Division with 2 numbers")

def calculator():
    intro()
    parser = argparse.ArgumentParser()
    parser.add_argument("--a", help="you are going to sum 2 numbers")
    parser.add_argument("--s", help="you are going to subtract 2 numbers")
    parser.add_argument("--m", help="you are going to multiplicate 2 numbers")
    parser.add_argument("--d", help="you are going to divide 2 numbers")
    parser.add_argument("x", help="the first number", type=int)
    parser.add_argument("y", help="the second number", type=int)
    args = parser.parse_args()
    if args.a:
        print(args.x + args.y)
    elif args.s:
        print(args.x - args.y)
    elif args.m:
        print(args.x * args.y)
    elif args.d:
        print(args.x / args.y)
    else:
        print("You did not choose a sign")