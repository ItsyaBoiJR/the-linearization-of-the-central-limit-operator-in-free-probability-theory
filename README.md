# The Linearization of the Central Limit Operator in Free Probability Theory

This repository contains an implementation of concepts proposed in the research paper "[The linearization of the central limit operator in free probability theory](https://arxiv.org/pdf/math/9810047v2)" by Michael Anshelevich. The paper investigates the Central Limit Theorem (CLT) as a fixed point problem and explores methods to linearize the central limit operator in both classical and free probability theory.

---

## Core Concepts

### Central Limit Theorem as a Fixed Point Problem
In classical probability theory, the CLT states that the sum of independent random variables approaches a Gaussian distribution as the number of variables grows. This paper reinterprets the CLT as a fixed point theorem, where a specific operator converges to a Gaussian distribution.

### Linearization of the Operator
The paper explores two approaches to linearize the central limit operator:
1. **Classical Probability Theory**: Linearization through dilation operators.
2. **Free Probability Theory**: Linearization using more general composition operators.

The linearization provides a "weak form" of the CLT, offering insights into the behavior of the operator before it converges to its fixed point.

---

## Repository Overview

This repository provides Python code with PyTorch for implementing the mathematical framework and ideas proposed in the paper. The implementation focuses on demonstrating key concepts, including:
- Fixed point analysis of the central limit operator.
- Simulation of classical and free probability scenarios.
- Visualization of the convergence towards Gaussian distributions.

This code is intended for researchers and enthusiasts who wish to explore the computational aspects of free probability theory and the linearization of operators.

---

## Features

1. **Central Limit Operator Simulation**:
   - Implements the operator described in the paper.
   - Simulates its behavior in classical and free probability settings.

2. **Linearization Methods**:
   - Applies dilation operators in classical probability.
   - Uses composition operators in free probability.

3. **Convergence Visualization**:
   - Provides plots and metrics to illustrate the operator's convergence toward its fixed point.

4. **Extensible Framework**:
   - Modular code structure for easy experimentation and extension.

---

## Installation

To run the code provided in this repository, ensure that Python and PyTorch are installed on your system. Clone the repository and install the required dependencies:

```bash
git clone https://github.com/your_username/linearization-clt.git
cd linearization-clt
pip install -r requirements.txt
```

---

## Usage

### Running the Simulation
To run the simulation for classical and free probability theory, use:

```bash
python simulate_clt.py
```

This will generate outputs and visualizations of the operator's behavior.

### Custom Parameters
Modify the `config.py` file to change parameters such as the number of iterations, probability distribution, or operator configurations.

---

## Code Structure

- **`simulate_clt.py`**: Main script to run the simulation and visualize results.
- **`operators.py`**: Contains implementations of central limit operators for classical and free probability.
- **`config.py`**: Configuration file for simulation parameters.
- **`utils.py`**: Utility functions for plotting and metric calculations.

---

## Examples

### Classical Probability Scenario
The code simulates the central limit operator using dilation methods and demonstrates convergence towards a Gaussian distribution.

### Free Probability Scenario
The code applies composition operators and visualizes the distinct behavior of the operator in free probability theory.

---

## Contributing

Contributions to improve the implementation or extend its functionality are welcome. Please follow the steps below:

1. Fork the repository.
2. Create a new branch: `git checkout -b feature-name`.
3. Commit changes: `git commit -m "Add feature-name"`.
4. Push to the branch: `git push origin feature-name`.
5. Open a pull request.

---

## References

- Michael Anshelevich, "[The linearization of the central limit operator in free probability theory](https://arxiv.org/pdf/math/9810047v2)", arXiv:math/9810047.

---

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.