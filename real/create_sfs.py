#! /usr/bin/python
import math
import random
import os
import subprocess
import argparse


GENOME_DIR = './data/'
DATA_DIR = GENOME_DIR
SVDSS_BIN = 'SVDSS'
os.makedirs(DATA_DIR, exist_ok=True)


def mutate(seq: str, p: float):
    out = []
    nucl = {'a', 'c', 'g', 't'}
    for base in seq.strip().lower():
        if random.random() < p:
            out.append(random.choice(tuple(nucl - {base})))
        else:
            out.append(base)
    return ''.join(out)


def simulate(ref: str, fmd: str, out: str, p: float):
    SVDSS_BIN = 'SVDSS'
    nucl = {'A', 'C', 'G', 'T'}
    smp = f'{DATA_DIR}sample.fq'

    if not os.path.isfile(smp):
        with open(ref, 'r') as ref_file:
            with open(smp, 'w') as sample_file:
                for line in ref_file:
                    if line.startswith('>'):
                        print(line.strip().replace('>', '@'), file=sample_file)
                    else:
                        print(mutate(line, p), file=sample_file)

    if not os.path.isfile(out):
        with open(out, 'w') as out_file:
            print('"l"', file=out_file)

    subprocess.run(
        f'{SVDSS_BIN} search --index {fmd} --fastx {smp} \
        --noassemble --bsize=50 2>/dev/null | cut -f2,3 >> {out}', 
        shell=True, check=True, text=True
    )
    if os.path.isfile(smp):
        os.remove(smp)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('name', type=str)

    args = parser.parse_args()
    NAME = GENOME_DIR + args.name

    p = 0.001
    if not os.path.isfile(f'{NAME}.fmd'):
        subprocess.run(
            f'{SVDSS_BIN} index -d {NAME}.fa -o {NAME}.fmd 2>/dev/null',
            shell=True, check=True, text=True
        )
        
    simulate(f'{NAME}.fa', f'{NAME}.fmd', f'{NAME}p{p:.5f}.sfs', p)

