# Properties of sample-specific strings

## Overview
This is an online appendix to the bachelor thesis named Properties of sample-specific strings. The repository contains scripts used in the thesis to compute simulations, analyze genomes and create plots.

The scripts are relatively standalone and they are meant to be run from the
directory where they are located, not from the root directory.

---

## Repository Structure

General options for scripts which create plots (those that contain "plot" in their filename) include triggers `-s` which saves the image and `-n` which blocks showing the image in matplotlib interactive interface.

### lengths
Here is examined the length and number of SFS in random sequences in the situation of one single-nucleotide mutation.

- `distribution.py`: this script runs creates a file containing lengths of simulated SFS
- `plot_distribution.py`: this plots the distribution of SFS according to the files created by `distribution.py`
- `length_func.py`: this makes a file of mean lengths across multiple lenghts of reference
- `plot_length_func.py`: this function plots the mean length across mmultiple lengths of reference N as a function of N
- `combined_plot_length_func.py`: plots average length of SFS as a function of reference length
- `number_distribution.py`: this outputs a file containing the number of SFS for one mutation
- `plot_number_distribution.py`: this uses the file created by `number_distribution.py` and plots the histogram of number of SFS for one mutation
- `plot_occ_func.py`: this uses the file created by `length_func.py` to plot the average number of SFS as a function of the length of reference
- `alt_distribution.py`: this is used to compute the distribution of $U_N$ according to Definition A
- `alt_len_func.py`: used to compute the value of $E(U_N)$ according to Definition A as a function of reference length
- `alt_plot_len_func.py`: uses the file created by `alt_len_func.py` to plot $E(U_N)$ according to Definition A as a function of reference length


### mult_mut_number
Here is examined the case of uniform probability of mutation.
- `number.py`: this outputs a file containing number of assembled and unassembled mutations for different probabilities of mutation
- `plot_sfs_prob.py`: this plots a probability that SFS starts at a random position of the target based on the output of `number.py`

### markov
Here are approximations of properties of SFS by the Markov chain model.

- `distribution.py`: this is approximation of the distribution of SFS length by Markov chain
- `sim_distribution.py`: this plots the comparison of the distribution of $U_N$ by simulation and Markov chain
- `mc_sim_func_comparison.py`: this plots comparison of $E(U_N)$ as a function of N via Markov chain and simulations
- `max_value.py`: this plots the probability of SFS having length in the label
- `variance_distribution.py`: this plots the variance of the distribution of SFS length approximated by Markov chain as a function of reference length
- `exact_value.py`: this prints a Markov chain estimated value of $E(U_N)$ for argument N
- `bound.py`: this estimates the probability of SFS starting at a random position of the target via Markov chain
- `simulate.py`: this computes the ratio of number of SFS to the length of the target using simulations
- `bound_sim_comp.py`: this compares the estimated probability of SFS starting at a random position of the sample via Markov chain with the numbers from simulations

### uncovered
Here are scripts that examine the existence of mutations uncovered by an SFS. Script `simulate.py` runs a simulations and saves data to a file, which is read by script `plot.py` and rendered into a histogram.

### real
Here are scripts analyzing properties of SFS in real genomes. The genome files are not included due to their size.
- `create_sfs.py`: this creates a mutated sequence from a genomic file and saves it to .sfs file
- `distr_plot.py`: this compares the distribution of SFS lengths in real genome to Markov chain estimated distribution
- `length_plot.py`: this plots SFS length according to its position in the target, it can also highlight annotation from file `censat.bed` for human chromosomes
- `images/*`: here are plots created by `length_plot.py` for every human chromosome

---

## Setup
The scripts are expected to work on Linux system.

### Prerequisites
- Python 3 with pip

### Installation

1. Set up SVDSS according to their instructions (https://github.com/Parsoa/SVDSS/).  Make sure it is executable from anywhere as command `SVDSS` (if using static binary from their site, you can do it e.g. by `sudo ln -s /path/to/your/binary/SVDSS /usr/local/bin/SVDSS`)

2. Clone the repository:
```bash
git clone https://github.com/your-username/sfs.git
cd sfs
pip install -r requirements.txt

