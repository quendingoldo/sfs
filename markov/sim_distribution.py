#! /usr/bin/python
import pandas as pd
import numpy as np
from numpy.linalg import matrix_power
import matplotlib.pyplot as plt 
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('-s', '--save', action='store_true')
parser.add_argument('-n', '--noshow', action='store_true')
args = parser.parse_args()

OUT_DIR = './data/'


if __name__ == '__main__':
    ns = [2**11, 2**12]
    fig, axs = plt.subplots(ncols=len(ns), sharex=True, figsize=(9, 5), dpi=200)
    for i in range(1, axs.shape[0]):
        axs[i].sharey(axs[0])
    min_len, max_len = float('inf'), float('-inf')
    for i in range(len(ns)):
        n = ns[i]
        file_prefix = f'{OUT_DIR}n{n:09}'
        lng = file_prefix + 'lengths.txt'
        lengths = []
        with open(lng, 'r') as lengths_file:
            for line in lengths_file:
                lengths.append(int(line.strip()))
        lengths = pd.Series(lengths)
        if min(lengths) < min_len:
            min_len = min(lengths)
        if max(lengths) > max_len:
            max_len = max(lengths)

        sim_data = lengths.value_counts().sort_index()
        sim_data = sim_data / sum(sim_data)

        mc_data = pd.Series()
        krange = range(5, 15) 
        for k in krange:
            P = np.array([
                [1-7/4**k, 3/4**k, 3/4**k, 0, 1/4**k],
                [0, 1-4/4**k, 0, 3/4**k, 1/4**k],
                [0, 0, 1-4/4**k, 3/4**k, 1/4**k],
                [0, 0, 0, 1-1/4**k, 1/4**k],
                [0, 0, 0, 0, 1]])
            Pn = matrix_power(P, 2*n)
            # mutation at start + k-2 mutations inside + mutation at end
            mc_data[k] = (Pn[0,3] * (k-2) + Pn[1,3] + Pn[2,3])
        mc_data = mc_data/sum(mc_data)
        
        df = pd.concat([sim_data, mc_data], axis=1)
        df.columns = ['simulation data', 'Markov chain data']
        df.plot(kind='bar', ax=axs[i], rot=0)
    for i in range(axs.shape[0]):
        axs[i].set_xlabel('length of SFS')
    axs[0].set_ylabel('probability')

    if args.save:
        plt.savefig(f'./images/mc_sim_distribution.pdf', bbox_inches='tight')    
    if args.noshow:
        plt.show()

