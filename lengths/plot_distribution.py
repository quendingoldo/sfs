#! /usr/bin/python
import math
import random
import argparse
import os
import subprocess
import threading
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt 


OUT_DIR = './data/'


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('-a', '--assemble', action='store_true')
    parser.add_argument('-s', '--save', action='store_true')
    parser.add_argument('-n', '--noshow', action='store_true')

    args = parser.parse_args()
    ass = args.assemble

    ns = [2**11, 2**12, 2**13, 2**14]
    fig, axs = plt.subplots(len(ns), 2, sharex=True, figsize=(9, 5), dpi=200)
    for i in range(1, axs.shape[0]):
        axs[i, 0].sharey(axs[0, 0])
        axs[i, 1].sharey(axs[0, 1])
    min_len, max_len = float('inf'), float('-inf')
    for i in range(len(ns)):
        n = ns[i]
        file_prefix = f'{OUT_DIR}n{n:09}{'ass' if ass else ''}'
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
        for log in (0, 1):
            axs[i, log].hist(lengths, density=True, 
                     bins=np.arange(min(lengths)-0.5, max(lengths)+1.5), log=bool(log))

        axs[i, 0].set_ylabel(f'N = $4^{{{np.emath.logn(4, 2*n):.2f}}}$') 
    for log in (0, 1):
        axs[len(ns)-1, log].set_xlabel('length of SFS')
    plt.xticks(range(min_len, max_len+1))
    if args.save:
        plt.savefig(f'./images/length_distribution.pdf', bbox_inches='tight')    
    if not args.noshow:
        plt.show()

