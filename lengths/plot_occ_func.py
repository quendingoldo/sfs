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

BASE = 4
OUT_DIR = './data/'

MEANS_FILE_NAME = OUT_DIR + 'means.txt'
df = pd.read_csv(MEANS_FILE_NAME) 
df['N'] = df['n'] * 2

def func(x, a, c):
    return a * np.emath.logn(BASE, x) + c

popt, pcov = curve_fit(func, df['N'], df['average number of SFS'])
df['log'] = popt[0] * np.emath.logn(BASE, df['N']) + popt[1]

plt.figure(figsize=(9, 5))
plt.plot(df['N'], df['log'], 
         label=f'${popt[0]:.3f}\cdot\log_{BASE}(N) + {popt[1]:.3f}$')
plt.scatter(df['N'], df['average number of SFS'], label='experimental values',
            s=20)
plt.xlabel('N')
plt.ylabel('mean number of SFS')
plt.legend()
if args.save:
    plt.savefig(f'./images/one_mutation_sfs_number.pdf', dpi=200, bbox_inches='tight')
if not args.noshow:
    plt.show()

