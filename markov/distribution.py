#! /usr/bin/python
import random
import argparse
import numpy as np
import pandas as pd
from numpy.linalg import matrix_power
import matplotlib.pyplot as plt

parser = argparse.ArgumentParser()
parser.add_argument('-s', '--save', action='store_true')
parser.add_argument('-n', '--noshow', action='store_true')
parser.add_argument('N', type=int)

args = parser.parse_args()
N = args.N

data = pd.Series()
krange = range(4, 15)
for k in krange:
    P = np.array([
        [1-7/4**k, 3/4**k, 3/4**k, 0, 1/4**k],
        [0, 1-4/4**k, 0, 3/4**k, 1/4**k],
        [0, 0, 1-4/4**k, 3/4**k, 1/4**k],
        [0, 0, 0, 1-1/4**k, 1/4**k],
        [0, 0, 0, 0, 1]])
    Pn = matrix_power(P, N)
    # mutation at start + k-2 mutations inside + mutation at end
    data[k] = (Pn[0,3] * (k-2) + Pn[1,3] + Pn[2,3])
#print(sum(data))
data = data/sum(data)



plt.figure(figsize=(9, 6))
plt.bar(krange, data, width=1)
plt.xticks(krange)
plt.xlabel('length of SFS')
plt.ylabel('probability ending as SFS')
plt.title(f'Probability that a random string of given length is SFS with N={N}')
if args.save:
    plt.savefig(f'./images/distribution_n{N:09}.png', dpi=120)
if not args.noshow:
    plt.show()

