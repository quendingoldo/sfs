#! /usr/bin/python
import math
import random
import os
import subprocess
import numpy as np
import threading


OUT_DIR = './data/'
DATA_DIR = OUT_DIR
os.makedirs(DATA_DIR, exist_ok=True)


def random_seq(length: int) -> str:
    nucl = ['A', 'C', 'G', 'T']
    return ''.join(random.choice(nucl) for _ in range(length))

def simulate(seq_length: int, out: str, index: int):
    SVDSS_BIN = 'SVDSS'


    file_prefix = f'{DATA_DIR}n{seq_length:09}i{index:09}'
    ref = file_prefix + 'read.fasta'
    idx = file_prefix + 'read.fmd'
    smp = file_prefix + 'sample.fq'

    with open(ref, 'w') as ref_file:
        print('>ref', file=ref_file)
        print(random_seq(seq_length), file=ref_file)

    subprocess.run(f'{SVDSS_BIN} index -d {ref} -o {idx} 2>/dev/null', 
                   shell=True, check=True, text=True)

    with open(smp, 'w') as sample_file:
        print(f'@sample', file=sample_file)
        print(random_seq(seq_length), file=sample_file)

    # this command finds sfs, filters out SFS close to edges, counts the rest
    # of them and prints the ratio of sfs to length of the target
    subprocess.run(
        f'''{SVDSS_BIN} search --index {idx} --fastx {smp} --noassemble --bsize={20} \
        2>/dev/null | awk '$2 >= 50 && $2 <{seq_length-50}' | wc -l | \
        awk '{{print "{2*(seq_length)},",$1/{seq_length-100}}}' >> {out}''',
        shell=True, check=True, text=True
    )
    for file in (ref, idx, smp):
        if os.path.isfile(file):
            os.remove(file)


if __name__ == '__main__':
    out = f'{OUT_DIR}sfs.txt'
    if not os.path.isfile(out):
        with open(out, 'w') as file:
            print('"N","p"', file=file)
    base = int(2.44*10**4)
    nrange = list(int(k*base) for k in (1, 1.5, 2, 3, 4, 6, 8, 12, 16, 24, 32))

    iterations = 40
    threads = [threading.Thread(target=simulate, args=(n, out, i)) 
               for i in range(iterations) for n in nrange]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

