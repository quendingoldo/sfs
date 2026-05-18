#! /usr/bin/python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import argparse
from numpy.linalg import matrix_power

parser = argparse.ArgumentParser()
parser.add_argument('name', type=str)
parser.add_argument('--save', '-s', action='store_true', help="Saves into a file")
parser.add_argument('-n', '--noshow', action='store_true')
args = parser.parse_args()

p = 0.001
########### insert the length and name of the sequence here ##############
N = 2*4641652
TITLE_NAME = 'E. coli'
END_RANGE = 20
##########################################################################
NAME = args.name


df = pd.read_csv(f'./data/{NAME}p{p:.5f}.sfs', delimiter='\t') 

print("median length:", df['l'].median())
print("mean length:", df['l'].mean())
print("max length:", df['l'].max())
print("min length:", df['l'].min())
real_data = df['l'].value_counts().sort_index()
real_data = real_data[real_data.index < END_RANGE]
real_data = real_data / sum(real_data)

mc_data = pd.Series()
krange = range(df['l'].min(), END_RANGE) 
for k in krange:
    P = np.array([
        [1-7/4**k, 3/4**k, 3/4**k, 0, 1/4**k],
        [0, 1-4/4**k, 0, 3/4**k, 1/4**k],
        [0, 0, 1-4/4**k, 3/4**k, 1/4**k],
        [0, 0, 0, 1-1/4**k, 1/4**k],
        [0, 0, 0, 0, 1]])
    Pn = matrix_power(P, N)
    # mutation at start + k-2 mutations inside + mutation at end
    mc_data[k] = (Pn[0,3] * (k-2) + Pn[1,3] + Pn[2,3])
mc_data = mc_data/sum(mc_data)

fig, axs = plt.subplots(1, 2, sharex=True, sharey=True, figsize=(9, 4), dpi=200)
axs[1].bar(krange, real_data, width=1)
axs[0].bar(krange, mc_data, width=1)
axs[0].set_xlabel('SFS length')
axs[0].set_ylabel('probability')
axs[1].set_xlabel('SFS length')
axs[0].set_title('Markov chain')
axs[1].set_title(TITLE_NAME)


if args.save:
    plt.savefig(f'./images/{NAME}_distribution.pdf', bbox_inches='tight')
if not args.noshow:
    plt.show()

