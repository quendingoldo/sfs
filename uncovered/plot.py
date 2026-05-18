#! /usr/bin/python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt 
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--save', '-s', action='store_true', help='Saves into a file')
parser.add_argument('--noshow', '-n', action='store_true', help='Does not show plot in interactive window')
parser.add_argument('--input', '-i', type=str, default='noncovered.txt', 
        help="Name of input file")
args = parser.parse_args()

OUT_DIR = './data/'
dest = f'{OUT_DIR}{args.input}'

plt.figure(figsize=(9, 5))

df = pd.read_csv(dest)
index = np.arange(0.0005, 0.1015, 0.001)
plt.hist(df[df['d'] == 1]['p'], bins=index, label=f'number of uncovered edge mutations')
plt.hist(df[df['d'] == 0]['p'], bins=index, label=f'number of uncovered non-edge mutations')

plt.xlabel('$p$')
plt.legend()

if args.save:
    plt.savefig(f'./images/noncovered.pdf', dpi=200, bbox_inches='tight')
if not args.noshow:
    plt.show()

