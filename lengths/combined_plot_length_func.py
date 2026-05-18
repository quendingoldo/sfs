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

########### UNASSEMBLED SFS #########
MEANS_FILE_NAME = OUT_DIR + f'means.txt'
df = pd.read_csv(MEANS_FILE_NAME) 
df['N'] = df['n'] * 2

def func(x, a, b):
    return a * np.emath.logn(4, x) + b

popt, pcov = curve_fit(func, df['N'], df['average SFS length'])
print("unassembled SFS length:", popt)
df['log'] = popt[0] * np.emath.logn(4, df['N']) + popt[1]
plt.figure(figsize=(9, 5), dpi=200)

# uncommenting this will show the fitted curve
#plt.plot(df['N'], df['log'], label=f'{popt[0]:.3f}$\log_4$(N) + {popt[1]:.3f}')
plt.plot(df['N'], df['average SFS length'], label='unassembled SFS')


############ ASSEMBLED SFS ###########
MEANS_FILE_NAME = OUT_DIR + f'assmeans.txt'
df = pd.read_csv(MEANS_FILE_NAME) 
df['N'] = df['n'] * 2
popt, pcov = curve_fit(func, df['N'], df['average SFS length'])
print("assembled SFS length:", popt)
df['log'] = popt[0] * np.emath.logn(4, df['N']) + popt[1]

# uncommenting this will show the fitted curve
#plt.plot(df['N'], df['log'], label=f'{popt[0]:.3f}$\log_4$(N) + {popt[1]:.3f}')
plt.plot(df['N'], df['average SFS length'], label='assembled SFS')
plt.xlabel('N')
plt.ylabel('mean length of SFS')
plt.legend()
plt.ylim(bottom=0)
if args.save:
    plt.savefig(f'./images/length_function.pdf', bbox_inches='tight')
if not args.noshow:
    plt.show()

