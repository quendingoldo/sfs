#! /usr/bin/python
import random
import numpy as np
import pandas as pd
from numpy.linalg import matrix_power
import matplotlib.pyplot as plt
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('n', type=int)
n = 2 * parser.parse_args().n # making it N (indexed length)

data = pd.Series()
krange = range(2, 50)
for k in krange:
    P = np.array([
        [1-7/4**k, 3/4**k, 3/4**k, 0, 1/4**k],
        [0, 1-4/4**k, 0, 3/4**k, 1/4**k],
        [0, 0, 1-4/4**k, 3/4**k, 1/4**k],
        [0, 0, 0, 1-1/4**k, 1/4**k],
        [0, 0, 0, 0, 1]])
    Pn = matrix_power(P, n)
    # mutation at start + k-2 mutations inside + mutation at end
    data[k] = Pn[0,3] * (k-2) + Pn[1,3] + Pn[2,3]
print(sum(data/sum(data) * krange))


