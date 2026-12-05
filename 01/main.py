import sys
from functools import reduce
from pathlib import Path

def parse_file(path: str):
    file = Path(path)
    if not file.exists():
        print(f"Invalid input data: {path}")
        exit(1)

    return file.read_text()

def multiply_top3(l: list):

    ids: list[int] =  [int(i) for i, _ in l][:3]
    return reduce(lambda a, b: a*b, ids, 1)
    

def main(data: str):

    ids = data.split()
    results = {}
    for i in ids:
        results.setdefault(i, 0)
        results[i] += 1

    top = sorted(results.items(), key=lambda item: item[1], reverse=True)
    bottom = sorted(results.items(), key=lambda item: item[1])
    
    print(f"Top 3 IDs: {multiply_top3(top)}")
    print(f"Bottom 3 IDs: {multiply_top3(bottom)}")
    

if __name__ == "__main__":
    data = parse_file(sys.argv[1])
    main(data)
