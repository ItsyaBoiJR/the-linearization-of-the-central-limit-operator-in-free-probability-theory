import numpy as np
import torch

class CentralLimitOperator:
    def __init__(self, num_samples, num_iterations):
        self.num_samples = num_samples
        self.num_iterations = num_iterations

    def classical_clt(self, data):
        """
        Classical Central Limit Theorem approximation.
        """
        mean = torch.mean(data)
        std = torch.std(data)
        normalized_data = (data - mean) / std
        return normalized_data

    def free_clt(self, data):
        """
        Free Central Limit Theorem approximation.
        """
        covariance = torch.cov(data)
        eigenvalues, _ = torch.linalg.eigh(covariance)
        normalized_data = data / torch.sqrt(torch.mean(eigenvalues))
        return normalized_data

    def linearize_operator(self, data, method="classical"):
        """
        Linearizes the central limit operator using the specified method.
        """
        if method == "classical":
            return self.classical_clt(data)
        elif method == "free":
            return self.free_clt(data)
        else:
            raise ValueError("Unknown method. Use 'classical' or 'free'.")

    def simulate(self, method="classical"):
        """
        Simulates the Central Limit Operator linearization process.
        """
        results = []
        for _ in range(self.num_iterations):
            data = torch.randn(self.num_samples)
            linearized_data = self.linearize_operator(data, method)
            results.append(linearized_data)
        return torch.stack(results)

if __name__ == '__main__':
    num_samples = 1000
    num_iterations = 10

    # Initialize the Central Limit Operator
    clo = CentralLimitOperator(num_samples, num_iterations)

    # Simulate using the classical method
    classical_results = clo.simulate(method="classical")
    print("Classical CLT Results (first iteration):")
    print(classical_results[0])

    # Simulate using the free probability method
    free_results = clo.simulate(method="free")
    print("\nFree CLT Results (first iteration):")
    print(free_results[0])