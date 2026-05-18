#! /usr/bin/python
import random
import numpy as np
import pandas as pd
from numpy.linalg import matrix_power
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('-s', '--save', action='store_true')
parser.add_argument('-n', '--noshow', action='store_true')
args = parser.parse_args()

data = pd.Series()
krange = range(2, 30)
nrange = list(range(1000, 100000, 1000)) + list(range(100000, 1600001, 5000))
exp_val = pd.Series()
variance = pd.Series()
for n in nrange:
    for k in krange:
        P = np.array([
            [1-7/4**k, 3/4**k, 3/4**k, 0, 1/4**k],
            [0, 1-4/4**k, 0, 3/4**k, 1/4**k],
            [0, 0, 1-4/4**k, 3/4**k, 1/4**k],
            [0, 0, 0, 1-1/4**k, 1/4**k],
            [0, 0, 0, 0, 1]])
        Pn = matrix_power(P, n)
        data[k] = k*Pn[0,3]
    data = data/sum(data)
    
    variance[n] = data.var()

plt.figure(figsize=(9,5))
plt.plot(nrange, variance, label='Markov chain - variance')
plt.xlabel('N')
plt.ylabel('variance')
if args.save:
    plt.savefig('./images/distribution_variance.pdf', 
            dpi=200, bbox_inches='tight')
if not args.noshow:
    plt.show()

