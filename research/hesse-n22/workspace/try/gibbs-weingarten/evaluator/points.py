"""Export independent Owen-style LMS+shift scrambled Sobol nets."""
import argparse
from pathlib import Path
import struct

from scipy.stats import qmc


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('output', type=Path)
    parser.add_argument('--power', type=int, default=14)
    parser.add_argument('--replicates', type=int, default=8)
    parser.add_argument('--seed', type=int, default=2601129)
    args = parser.parse_args()
    with args.output.open('wb') as out:
        out.write(struct.pack('=4I', 12, 1 << args.power, args.replicates, args.seed))
        for scramble in range(args.replicates + 1):
            # The first independent scramble is reserved exclusively for training.
            coordinates = qmc.Sobol(12, scramble=True, seed=args.seed + scramble,
                                    optimization=None).random_base2(args.power)
            coordinates.tofile(out)


if __name__ == '__main__':
    main()
