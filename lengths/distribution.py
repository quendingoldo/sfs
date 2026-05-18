#! /usr/bin/python
import math
import random
import argparse
import os
import subprocess
import threading


OUT_DIR = './data/'
DATA_DIR = OUT_DIR
os.makedirs(DATA_DIR, exist_ok=True)


def random_seq(length: int) -> str:
    nucl = ['A', 'C', 'G', 'T']
    return ''.join(random.choice(nucl) for _ in range(length))

def replace_char(string: str, position: int, new_char: str) -> str:
    return string[:position] + new_char + string[position+1:]

def simulate(seq_length: int, index: int, out: str, ass: bool):
    SVDSS_BIN = 'SVDSS'
    nucl = {'A', 'C', 'G', 'T'}
    file_prefix = f'{DATA_DIR}{index:09}n{seq_length:09}'
    ref = file_prefix + 'read.fasta'
    idx = file_prefix + 'read.fmd'
    smp = file_prefix + 'sample.fq'

    ref_seq = random_seq(seq_length)
    chg_seq = replace_char(ref_seq, seq_length//2, 
                           random.choice(list(nucl-{ref_seq[seq_length//2]})))
    with open(ref, 'w') as ref_file:
        print('>read', file=ref_file)
        print(ref_seq, file=ref_file)
    del ref_seq

    subprocess.run(f'{SVDSS_BIN} index -d {ref} -o {idx} 2>/dev/null', 
                   shell=True, check=True, text=True)

    with open(smp, 'w') as sample_file:
        print('@sample', file=sample_file)
        print(chg_seq, file=sample_file)
    del chg_seq

    subprocess.run(
        f'{SVDSS_BIN} search --index {idx} --fastx {smp} \
        {'--noassemble' if not ass else ''} --bsize=4 >> {out} 2>/dev/null', 
        shell=True, check=True, text=True
    )
    if os.path.isfile(ref):
        os.remove(ref)
    if os.path.isfile(idx):
        os.remove(idx)
    if os.path.isfile(smp):
        os.remove(smp)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('n', type=int)
    parser.add_argument('iterations', type=int)
    parser.add_argument('-a', '--assemble', action='store_true')

    args = parser.parse_args()
    n = args.n
    iterations = args.iterations
    ass = args.assemble

    file_prefix = f'{OUT_DIR}n{n:09}{'ass' if ass else ''}'
    out = file_prefix + 'sfs.txt'
    lng = file_prefix + 'lengths.txt'

    if out in os.listdir(OUT_DIR):
        os.remove(out)

    threads = [threading.Thread(target=simulate, args=(n, i, out, ass)) 
               for i in range(iterations)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    subprocess.run(f'cat {out} | cut -f 3 > {lng}',
                   shell=True, check=True, text=True)

    if os.path.isfile(out):
        os.remove(out)

