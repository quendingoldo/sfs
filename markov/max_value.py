#! /usr/bin/python
import random
import numpy as np
import pandas as pd
from numpy.linalg import matrix_power
import matplotlib.pyplot as plt
from labellines import labelLines
from scipy.optimize import curve_fit
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('-s', '--save', action='store_true')
parser.add_argument('-n', '--noshow', action='store_true')
args = parser.parse_args()

data = pd.Series()
krange = range(2, 15)
nrange = list(range(50, 1000, 10)) + list(range(1000, 10000, 100))\
         + list(range(10000, 3000001, 1000))
df = pd.DataFrame()

mx = pd.Series()
mx2 = pd.Series()
for n in nrange:
    for k in krange:
        P = np.array([
            [1-7/4**k, 3/4**k, 3/4**k, 0, 1/4**k],
            [0, 1-4/4**k, 0, 3/4**k, 1/4**k],
            [0, 0, 1-4/4**k, 3/4**k, 1/4**k],
            [0, 0, 0, 1-1/4**k, 1/4**k],
            [0, 0, 0, 0, 1]])
        Pn = matrix_power(P, n)
        data[k] = k*Pn[1,3]#Pn[0,3] * (k-2) + Pn[1,3] + Pn[2,3]
    df[n] = data / sum(data)

df = df.transpose()

plt.figure(figsize=(9,4))
for k in krange:
    line = plt.plot(nrange, df[k], label=str(k))
plt.xlabel('N')
plt.ylabel('probability of SFS having the labelled length')
labelLines(plt.gca().get_lines(), xvals=[df[k].idxmax() for k in krange])
plt.xscale('log')
if args.save:
    plt.savefig('./images/continuous_distribution.pdf', 
            dpi=200, bbox_inches='tight')
if not args.noshow:
    plt.show()

