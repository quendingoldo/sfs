#! /usr/bin/python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt 
import math
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('-s', '--save', action='store_true')
parser.add_argument('-n', '--noshow', action='store_true')
args = parser.parse_args()

OUT_DIR = './data/'

plt.figure(figsize=(9, 5))

ns = (2000, 4000, 8000, 16000, 32000, 128000, 512000, 2048000)
logs = list(np.log(n//2000) for n in ns)

for n in ns:
    num = f'{OUT_DIR}n{n}number.txt'

    df = pd.read_csv(num)
    df = df[df['p'] <= 0.5]
    df = df.groupby('p').mean()
    #df['ass_smooth'] = df['ass'].rolling(window=10, center=True).mean()
    #df['unass_smooth'] = df['unass'].rolling(window=10, center=True).mean()

    color = round(55+(min(logs)+max(logs)-np.log(n//2000))/max(logs)*200)
    plt.plot(df.index, df['ass']/n,# if n > 10**5 else 'ass_smooth']/n, 
             label=f'p(assembled SFS) n={n}',
             color=f'#00{color:02x}00', linewidth=1)
    plt.plot(df.index, df['unass']/n,# if n > 10**5 else 'unass_smooth']/n, 
             label=f'p(unassembled SFS) n={n}',
             color=f'#0000{color:02x}', linewidth=1)

ax = plt.gca()
ax.set_xlim([-0.003, 0.303])
ax.set_ylim([-0.001, 0.035])
plt.xlabel('$p$')
plt.ylabel('probability of SFS starting at a random position')
if args.save:
    plt.savefig(f'./images/multiple_mutations_zoomed.pdf', 
            dpi=200, bbox_inches='tight')
if not args.noshow:
    plt.show()

