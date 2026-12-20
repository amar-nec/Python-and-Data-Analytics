# Amarnath Pohanerkar
# Date - 11-05-2026
# Random number simulation

# importing required libraries.
import numpy as np
import matplotlib.pyplot as plt

# defined variables for number of rolls.
NUM_ROLLS = 100_000
# defined list for even numbers.
EVEN_SUMS = [2, 4, 6, 8, 10, 12]



# Simulate rolling two six-sided dice 100,000 times
die1 = np.random.randint(1, 7, size=NUM_ROLLS)
die2 = np.random.randint(1, 7, size=NUM_ROLLS)
sums = die1 + die2

# Count how many times each even sum occurred
counts = [int(np.sum(sums == s)) for s in EVEN_SUMS]

# Display results
print(f"Results of {NUM_ROLLS:,} rolls of two dice (even sums only):")
print(f"{'Sum':>4} {'Count':>8} {'Probability':>12}")
for s, c in zip(EVEN_SUMS, counts):
        print(f"{s:>4} {c:>8,} {c / NUM_ROLLS:>12.4f}")

# Plot frequency histogram
plt.figure(figsize=(8, 5))
plt.bar(EVEN_SUMS, counts, width=1.6, color="steelblue", edgecolor="black")
plt.xticks(EVEN_SUMS)
plt.xlabel("Sum of Two Dice")
plt.ylabel("Frequency")
plt.title(f"Even Sums from {NUM_ROLLS:,} Rolls of Two Dice")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()

