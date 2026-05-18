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

OUT_DIR = './data/'
plt.figure(figsize=(9, 5), dpi=200)

def func(x, a, b):
    return a * np.emath.logn(4, x) + b


for alt in ['', 'alt_']:
    MEANS_FILE_NAME = OUT_DIR + alt + 'means.txt'
    df = pd.read_csv(MEANS_FILE_NAME) 
    df['N'] = df['n'] * 2

    popt, pcov = curve_fit(func, df['N'], df['average SFS length'])
    print(alt, *popt)

    #df['log'] = popt[0] * np.emath.logn(4, df['n']) + popt[1]
    #plt.plot(df['n'], df['log'], label=f'{popt[0]:.3f}log4(n) + {popt[1]:.3f}')
    plt.scatter(df['N'], df['average SFS length'], 
        label='Definition A' if not alt else 'Definition B', alpha=0.6, s=20)


plt.xlabel('N')
plt.ylabel('mean SFS length')
plt.legend()
if args.save:
    plt.savefig(f'./images/length_def_comparison.pdf', bbox_inches='tight')
if not args.noshow:
    plt.show()

