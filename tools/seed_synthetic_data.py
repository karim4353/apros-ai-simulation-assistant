#!/usr/bin/env python3
from surrogate.sim import generate_dataset
import argparse
parser = argparse.ArgumentParser()
parser.add_argument('--out', default='surrogate/data/train.csv')
parser.add_argument('--n', type=int, default=200)
args = parser.parse_args()
generate_dataset(args.out, n=args.n)
print('Wrote', args.out)
