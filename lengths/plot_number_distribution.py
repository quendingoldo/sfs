#! /usr/bin/python
import argparse
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt 


OUT_DIR = './data/'
parser = argparse.ArgumentParser()
parser.add_argument('-s', '--save', action='store_true')
parser.add_argument('-n', '--noshow', action='store_true')
args = parser.parse_args()

if __name__ == '__main__':
    ns = [2**11, 2**13, 2**17, 2**24]
    fig, axs = plt.subplots(1, len(ns), sharey=True, sharex=True, figsize=(9, 3), dpi=200)
    for i in range(len(ns)):
        n = ns[i]
        file_prefix = f'{OUT_DIR}n{n:09}'
        num = file_prefix + 'number.txt'
        numbers = []
        with open(num, 'r') as numbers_file:
            for line in numbers_file:
                numbers.append(int(line.strip()))
        numbers = pd.Series(numbers)
        axs[i].hist(numbers, density=True, 
                 bins=np.arange(min(numbers)-0.5, max(numbers)+1.5))
        axs[i].set_xlabel('SFS number') 
        axs[i].set_title(f'N = {2*n} = $2^{{{int(np.log2(n)+1)}}}$')
    axs[0].set_ylabel('frequency')
    if args.save:
        plt.savefig(f'./images/number_distribution.pdf', bbox_inches='tight')    
    if not args.noshow:
        plt.show()

