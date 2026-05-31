# Recursive Square Sequence

This repository demonstrates an algebraic observation detailing how to calculate the square of any number $N$ through a specific sequence of recursive additions, rather than multiplication.

## The Mathematical Concept

The logic relies on breaking down the difference between consecutive squares. It begins with the observation that:

$$(n-1) + (n-1)^2 + n = n^2$$

By expanding and applying this logic recursively down to 1, we can calculate $N^2$ by adding every integer up to $N-1$ twice, and adding $N$ once. 

The resulting generalized sequence is:
$$1 + 1 + 2 + 2 + 3 + 3 + \dots + (N-1) + (N-1) + N = N^2$$

### Examples:
* **For N = 4:**
  `1 + 1 + 2 + 2 + 3 + 3 + 4 = 16` ($4^2$)
* **For N = 5:**
  `1 + 1 + 2 + 2 + 3 + 3 + 4 + 4 + 5 = 25` ($5^2$)

## The Code

`square_sequence.py` contains a Python implementation of this logic. It includes:
1. A function to generate the exact additive sequence for any given $N$.
2. A verification test that compares the sequence sum to standard $N^2$.
3. A visualization using `matplotlib` that generates a scatter plot mapping how the linear steps compile into a perfect parabolic curve.

## How to Run

1. Clone the repository to your local machine.
2. Ensure you have `matplotlib` installed in your Python environment:
   ```bash
   pip install matplotlib
   
