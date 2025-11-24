📚 Assignment 6: Medians, Order Statistics & Elementary Data Structures
Overview
This repository contains implementations and analyses for Assignment 6, divided into two parts:
Part 1 – Selection Algorithms (Medians & Order Statistics)
Part 2 – Elementary Data Structures (Arrays, Stacks, Queues, Linked Lists)
The goal of this assignment is to deepen understanding of algorithms, data structures, and their practical applications. The repository includes Python implementations, empirical performance analysis, and example usage.

Part 1: Implementation and Analysis of Selection Algorithms
1.1 Objective
Implement algorithms to select the kth smallest element in an array.
Include both:
Deterministic algorithm (Median of Medians) — worst-case O(n)
Randomized algorithm (Quickselect) — expected O(n)
Handle edge cases such as duplicate elements.
1.2 Folder Structure
Part1/
├── deterministic_select.py       # Deterministic selection implementation
├── randomized_select.py          # Randomized Quickselect implementation
├── empirical_analysis.py         # Performance testing script
└── report.pdf                    # Analysis and results
1.3 How to Run
# Test deterministic selection
python Part1/deterministic_select.py

# Test randomized selection
python Part1/randomized_select.py

# Run empirical analysis and generate performance plots
python Part1/empirical_analysis.py
1.4 Key Features
Both algorithms are implemented efficiently and handle duplicate elements.
Empirical analysis compares running times on different input sizes and distributions (random, sorted, reverse-sorted).
The report provides:
Time complexity discussion (worst-case vs expected)
Space complexity considerations
Observed empirical results with plots

Part 2: Elementary Data Structures Implementation and Discussion
2.1 Objective
Implement fundamental data structures in Python:
Arrays & Matrices: basic insertion, deletion, access
Stacks & Queues: LIFO and FIFO operations
Linked Lists: singly linked lists with insert, delete, traverse
Optional: rooted trees
Analyze performance and practical applications.

2.2 Folder Structure
Part2/
├── arrays.py                     # Array and Matrix implementation
├── stack_queue.py                # Stack and Queue implementation
├── linked_list.py                # Singly Linked List implementation
├── main.py                        # Demo script for all structures
└── report.pdf                     # Analysis and practical discussion

2.3 How to Run
# Run the demonstration for all Part 2 data structures
python Part2/main.py

Prints example operations and verifies correctness.
Demonstrates basic operations: insertion, deletion, traversal, push/pop, enqueue/dequeue.
2.4 Observations & Analysis
Arrays: fast random access (O(1)), insertion/deletion (O(n))
Linked Lists: efficient insert/delete at head (O(1)), sequential access (O(n))
Stacks/Queues: demonstrate LIFO/FIFO behavior
Trade-offs: arrays are better for memory locality, linked lists are better for frequent insertions/deletions

Part 3: Empirical Analysis (Selection Algorithms)
Performance comparison between deterministic and randomized selection algorithms.
Running time evaluated for varying input sizes and distributions.
Plots are generated in the /plots folder for visual analysis.
How to Run All Parts
Clone the repository:
git clone git@github.com:MaheshGaireUCumberlands/Medians-and-Order-Statistics.git
cd Medians-and-Order-Statistics

Install dependencies (for plotting):
pip install matplotlib
Run Part 1:
python Part1/deterministic_select.py
python Part1/randomized_select.py
python Part1/empirical_analysis.py
Run Part 2:
python Part2/main.py
References
Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). Introduction to Algorithms (4th ed.). MIT Press.
Sedgewick, R., & Wayne, K. (2021). Algorithms (4th ed.). Addison-Wesley.
O’Neil, C. (2016). Weapons of Math Destruction: How Big Data Increases Inequality and Threatens Democracy. Crown.
Author
Mahesh Gaire
Full Stack Java Developer | LinkedIn
