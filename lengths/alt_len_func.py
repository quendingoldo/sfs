#! /usr/bin/python
from distribution import simulate
from alt_distribution import simulate as alt_simulate
import os
import threading
import subprocess

OUT_DIR = './data/'
DATA_DIR = OUT_DIR
os.makedirs(DATA_DIR, exist_ok=True)
ITERATIONS = 1000


for alt in ['', 'alt_']:
    MEANS_FILE_NAME = OUT_DIR + alt + 'means.txt'
    with open(MEANS_FILE_NAME, 'w') as means_file:
        print(f'"n","average SFS length","average number of SFS"', file=means_file)

    for n in [*range(50, 300, 50), *range(300, 6001, 100)]:
        iterations = ITERATIONS
        file_infix = f'n{n:09}i{iterations:09}'
        out = DATA_DIR + file_infix + 'sfs.txt'
        lng = OUT_DIR + file_infix + alt + 'lengths.txt'

        if os.path.isfile(out):
            os.remove(out)

        threads = [threading.Thread(target=alt_simulate if alt else simulate, 
                   args=(n, i, out, False)) for i in range(iterations)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()

        if not alt:
            subprocess.run(f'cat {out} | cut -f 3 > {lng}', 
                           shell=True, check=True, text=True)
        else:
            subprocess.run(f'cat {out} > {lng}', 
                           shell=True, check=True, text=True)

        if os.path.isfile(out):
            os.remove(out)

        lengths = []
        with open(lng, 'r') as lengths_file:
            for line in lengths_file:
                lengths.append(float(line.strip()))
        if os.path.isfile(lng):
            os.remove(lng)
        with open(MEANS_FILE_NAME, 'a') as means_file:
            print(f'{n},{sum(lengths)/len(lengths)},{len(lengths)/iterations}', file=means_file)

