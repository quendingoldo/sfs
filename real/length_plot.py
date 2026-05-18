#! /usr/bin/python
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Patch
import argparse
import subprocess
import os

parser = argparse.ArgumentParser()
parser.add_argument('name', type=str, help="Name of the sequence and file NAME.fa")
parser.add_argument('--sfs', '-c', action='store_true', 
                    help=f"Create or extend sfs file")
parser.add_argument('--window', type=int, default=50, 
                    help="Window size for rolling median, default 50")
parser.add_argument('--save', '-s', action='store_true', help="Saves into a file")
parser.add_argument('--satellite', '-t', action='store_true', 
                    help=f"Plots annotation of satellites")
parser.add_argument('--excludesat', '-e', action='store_true', 
                    help=f"Excludes regions from satellites")
parser.add_argument('--noshow', '-n', action='store_true', 
                    help=f"Does not show plot in interactive window.")
parser.add_argument('--xmin', type=float, default=None, help="Lower limit of x-axis")
parser.add_argument('--xmax', type=float, default=None, help="Upper limit of x-axis")
parser.add_argument('--p', type=float, default=0.001, 
    help="Probability of mutation (determines data file), default 0.001")
args = parser.parse_args()
NAME = args.name
window = args.window
p = args.p

DATA_DIR = './data/'
HG_FILE = DATA_DIR + 'hs1.fa'
SFS_FILE = f'{DATA_DIR}{NAME}p{p:.5f}.sfs'
if not os.path.isfile(SFS_FILE):
    args.sfs = True

if args.sfs:
    if not os.path.isfile(f'{DATA_DIR}{NAME}.fa'):
        subprocess.run(f"samtools faidx {HG_FILE} {NAME} > {DATA_DIR}{NAME}.fa",
                       check=True, text=True, shell=True)
    print("Running create_sfs.py ...")
    subprocess.run(f"python create_sfs.py {NAME}", check=True, text=True, shell=True)
    print("Finished create_sfs.py.")

CENSAT_FILE = 'censat.bed'
plt.figure(figsize=(9, 5), dpi=200)
plt.xlabel('position')
plt.ylabel('SFS length')

df = pd.read_csv(SFS_FILE, delimiter='\t').sort_index()
if args.xmin is not None:
    df = df.loc[df.index > args.xmin]
    plt.xlim(left=args.xmin)
if args.xmax is not None:
    df = df.loc[df.index < args.xmax]
    plt.xlim(right=args.xmax)

df['rolling'] = df['l'].rolling(window).median()

if args.satellite:
    censat = pd.read_csv(CENSAT_FILE, delimiter='\t')
    censat = censat.query("chrom == @NAME and not name.str.startswith('ct')")

    for row in censat.itertuples(index=False):
        r, g, b = tuple(map(int, row.itemRgb.split(',')))
        rect = Rectangle((row.chromStart, df['rolling'].min()-0.5), 
                         row.chromEnd-row.chromStart,
                         df['rolling'].max()-df['rolling'].min()+1, 
                         facecolor=f'#{r:02x}{g:02x}{b:02x}', alpha=0.1,
                         edgecolor=None)
        if args.excludesat:
            df = df.loc[(df.index < row.chromStart-1000) | (df.index > row.chromEnd+1000)]
        else:
            plt.gca().add_patch(rect)
            

print("median length:", df['l'].median())
print("mean length:", df['l'].mean())
print("max length:", df['l'].max())
print("min length:", df['l'].min())

plt.scatter(df.index, df['rolling'], s=0.2, alpha=0.1, color='black', rasterized=True)

if args.save:
    plt.savefig(f'./images/{NAME}_w{window}.pdf', bbox_inches='tight')
if not args.noshow:
    plt.show()

