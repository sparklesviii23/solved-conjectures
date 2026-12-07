"""Exact gap counts for rectangles of widths 5, 7, 9 and 11."""

# Width: (period, start, prefix starting at 0, cycle starting at start).
TABLES = {
    5: (5, 16, [0,5,2,3,4,4,1,2,3,4,0,1,2,3,4,4],
         [1,2,3,4,0]),
    7: (7, 11, [0,7,2,5,4,3,2,4,3,2,5],
         [4,3,2,0,3,2,1]),
    9: (17, 28, [0,9,2,3,4,5,2,3,4,5,2,3,4,5,6,3,4,4,1,6,3,4,5,6,3,4,5,6],
         [3,4,5,6,3,4,4,5,2,3,4,5,2,3,4,5,2]),
    11: (35, 23, [0,11,2,5,4,3,2,5,4,3,6,5,4,3,6,5,4,3,6,5,4,3,2],
         [5,4,3,6,5,4,7,6,5,4,7,6,4,3,6,5,4,3,6,5,4,3,6,5,4,3,6,5,4,3,6,5,4,3,6]),
}


def excess(width, length):
    p, start, prefix, cycle = TABLES[width]
    if length < 0:
        raise ValueError('length must be nonnegative')
    return prefix[length] if length < start else cycle[(length-start) % p]


def gaps(width, length):
    return length // TABLES[width][0] + excess(width, length)


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('width', type=int, choices=TABLES)
    parser.add_argument('length', type=int)
    args = parser.parse_args()
    print(gaps(args.width, args.length))
