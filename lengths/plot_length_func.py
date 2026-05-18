#! /usr/bin/python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import math
from scipy.optimize import curve_fit
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('-s', '--save', action='store_true')
parser.add_argument('-n', '--noshow', action='store_true')
args = parser.parse_args()

ASS = False
OUT_DIR = './data/'

MEANS_FILE_NAME = OUT_DIR + f'{'ass' if ASS else ''}means.txt'
df = pd.read_csv(MEANS_FILE_NAME) 

df['N'] = 2*df['n']

def func(x, a, b):
    return a * np.emath.logn(4, x) + b

popt, pcov = curve_fit(func, df['N'], df['average SFS length'])


df['log'] = popt[0] * np.emath.logn(4, df['N']) + popt[1]
plt.figure(figsize=(9, 5))
plt.plot(df['N'], df['log'], color='orange', 
         label=f'${popt[0]:.3f}\cdot\log_4(N) + {popt[1]:.3f}$')
plt.scatter(df['N'], df['average SFS length'], label='experimental values')
plt.xlabel('N')
plt.ylabel('mean length of SFS')
plt.legend()
if args.save:
    plt.savefig(f'./images/length_log_comparison.pdf', dpi=200, bbox_inches='tight')
if not args.noshow:
    plt.show()

