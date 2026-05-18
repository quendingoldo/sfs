#! /usr/bin/python
import math
import random
import os
import subprocess
import threading
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt 
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--output', '-o', type=str, default='noncovered.txt',
    help="Name of file where data will be saved")
args = parser.parse_args()
OUT_DIR = './data/'
DATA_DIR = OUT_DIR
os.makedirs(DATA_DIR, exist_ok=True)

def random_seq(length: int) -> str:
    nucl = ['A', 'C', 'G', 'T']
    return ''.join(random.choice(nucl) for _ in range(length))

def replace_char(string: str, position: int, new_char: str) -> str:
    return string[position:] + new_char + string[:position]

def simulate(seq_length: int, p: float, index: int, dest: str):
    SVDSS_BIN = 'SVDSS'
    nucl = {'A', 'C', 'G', 'T'}
    file_prefix = f'{DATA_DIR}n{seq_length:09}p{round(p, 4)}i{index:09}'
    ref = file_prefix + 'read.fasta'
    idx = file_prefix + 'read.fmd'
    smp = file_prefix + 'sample.fq'
    out = file_prefix + 'inter.txt'

    ref_seq = random_seq(seq_length)
    chg_seq = list(ref_seq)
    with open(ref, 'w') as ref_file:
        print('>read', file=ref_file)
        print(ref_seq, file=ref_file)
    del ref_seq
    mutations = list()
    for i in range(seq_length):
        if random.random() < p:
            chg_seq[i] = random.choice(list(nucl-{chg_seq[i]}))              
            mutations.append(i)
    chg_seq = ''.join(chg_seq)
    with open(smp, 'w') as sample_file:
        print('@sample', file=sample_file)
        print(chg_seq, file=sample_file)
    del chg_seq

    subprocess.run(f'{SVDSS_BIN} index -d {ref} -o {idx} 2>/dev/null', 
                   shell=True, check=True, text=True)

    subprocess.run(
        f'{SVDSS_BIN} search --index {idx} --fastx {smp} \
         --bsize=4 2>/dev/null > {out}', 
        shell=True, check=True, text=True
    )
    covered = np.zeros(n, dtype=bool)
    with open(out, 'r') as out_file:
        for line in out_file:
            sample, pos, l, sth = line.strip().split('\t')
            pos, l = int(pos), int(l)
            covered[pos:pos+l] = True
    with open(dest, 'a') as dest_file:
        for mutation in mutations:
            if not covered[mutation]:
                print(f'{n},{p:.3f},{int(mutation in (mutations[0], mutations[-1]))}',
                      file=dest_file)

    if os.path.isfile(out):
        os.remove(out)
    if os.path.isfile(ref):
        os.remove(ref)
    if os.path.isfile(idx):
        os.remove(idx)
    if os.path.isfile(smp):
        os.remove(smp)

for n in (10000,):
    iterations = 100
    dest = f'{OUT_DIR}{args.output}'
    with open(dest, 'w') as dest_file:
        print('"n","p","d"', file=dest_file)
    threads = [threading.Thread(target=simulate, args=(n, p, i, dest)) 
               for p in np.arange(0.100, 0.501, 0.000) for i in range(iterations)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

