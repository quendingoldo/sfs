#! /usr/bin/python
import math
import random
import argparse
import os
import subprocess
import threading
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt 
import subprocess

OUT_DIR = './data/'
DATA_DIR = OUT_DIR
os.makedirs(DATA_DIR, exist_ok=True)

def random_seq(length: int) -> str:
    nucl = ['A', 'C', 'G', 'T']
    return ''.join(random.choice(nucl) for _ in range(length))

def replace_char(string: str, position: int, new_char: str) -> str:
    return string[position:] + new_char + string[:position]

def simulate(seq_length: int, p: float, index: int, num: str):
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
    counter = 0
    for i in range(seq_length):
        if random.random() < p:
            counter += 1
            chg_seq[i] = random.choice(list(nucl-{chg_seq[i]}))              
    chg_seq = ''.join(chg_seq)
    with open(smp, 'w') as sample_file:
        print('@sample', file=sample_file)
        print(chg_seq, file=sample_file)
    del chg_seq

    subprocess.run(f'{SVDSS_BIN} index -d {ref} -o {idx} 2>/dev/null', 
                   shell=True, check=True, text=True)

    subprocess.run(
        f'{SVDSS_BIN} search --index {idx} --fastx {smp} \
         --bsize=4 2>/dev/null | wc -l > {out}', 
        shell=True, check=True, text=True
    )
    with open(out, 'r') as out_file:
        ass_number = int(out_file.readline().strip())
    subprocess.run(
        f'{SVDSS_BIN} search --index {idx} --fastx {smp} \
         --noassemble --bsize=4 2>/dev/null | wc -l > {out}', 
        shell=True, check=True, text=True
    )
    with open(out, 'r') as out_file:
        unass_number = int(out_file.readline().strip())
    with open(num, 'a') as num_file:
        print(f'{round(p, 3)},{counter},{unass_number},{ass_number}', file=num_file)

    if os.path.isfile(out):
        os.remove(out)
    if os.path.isfile(ref):
        os.remove(ref)
    if os.path.isfile(idx):
        os.remove(idx)
    if os.path.isfile(smp):
        os.remove(smp)

for n in (2000, 4000, 8000):#, 16000, 32000):
    iterations = 25
    num = f'{OUT_DIR}n{n:}number.txt'
    #with open(num, 'w') as num_file:
    #    print('"p","mutations","unass","ass"', file=num_file)

    threads = [threading.Thread(target=simulate, args=(n, p, i, num)) 
               for p in np.arange(0.002, 0.501, 0.002) for i in range(iterations)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

