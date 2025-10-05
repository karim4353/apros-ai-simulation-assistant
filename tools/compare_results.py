#!/usr/bin/env python3
import csv,sys,os
from glob import glob
import pandas as pd
import argparse
parser = argparse.ArgumentParser()
parser.add_argument('--input', default='experiments/results')
parser.add_argument('--out', default='experiments/final_report.csv')
args = parser.parse_args()
rows = []
for f in glob(os.path.join(args.input,'*.csv')):
    df = pd.read_csv(f)
    rows.append(df)
if rows:
    out = pd.concat(rows, ignore_index=True)
    out.to_csv(args.out, index=False)
    print('Wrote', args.out)
else:
    print('No CSVs found in', args.input)
