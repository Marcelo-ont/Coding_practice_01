import argparse
parser = argparse.ArgumentParser()
parser.add_argument("x", help="the first number", type=int)
parser.add_argument("y", help="the second number", type=int)
args = parser.parse_args()
print(args.x + args.y)