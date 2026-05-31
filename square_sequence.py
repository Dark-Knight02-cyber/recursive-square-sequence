import matplotlib.pyplot as plt

def generate_square_sequence(n):
    """
    Generates the sequence of numbers that sum to n^2 based on the formula:
    1 + 1 + 2 + 2 + ... + (n-1) + (n-1) + n = n^2
    """
    if n <= 0:
        return [0]
        
    sequence = []
    for i in range(1, n):
        sequence.extend([i, i])
    sequence.append(n)
    return sequence

def verify_and_visualize(max_n):
    """
    Verifies the math for numbers 1 through max_n and plots the results.
    """
    n_values = list(range(1, max_n + 1))
    calculated_squares = []
    
    print(f"{'N':<5} | {'Sequence Sum':<15} | {'N^2':<5} | {'Match?':<10}")
    print("-" * 45)
    
    for n in n_values:
        seq = generate_square_sequence(n)
        seq_sum = sum(seq)
        actual_square = n**2
        calculated_squares.append(seq_sum)
        
        is_match = seq_sum == actual_square
        print(f"{n:<5} | {seq_sum:<15} | {actual_square:<5} | {is_match}")

    # Generate a scatter plot to visualize the parabolic curve
    plt.figure(figsize=(10, 6))
    plt.scatter(n_values, calculated_squares, color='blue', label='Sum of Sequence', zorder=5)
    plt.plot(n_values, [x**2 for x in n_values], color='red', linestyle='--', label='y = x^2', alpha=0.7)
    
    plt.title('Visualizing the Sum of Recursive Addition vs. N^2')
    plt.xlabel('N')
    plt.ylabel('Resulting Sum / N^2')
    plt.legend()
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.show()

if __name__ == "__main__":
    # Test and visualize for the first 20 numbers
    verify_and_visualize(20)
