import pennylane as qml
import numpy as np


# PARTNER B - CONSTANT ORACLE
def oracle_b_const(n):
    """
    Constant function: f(x) = 1
    """
    qml.PauliX(wires=n)


# PARTNER B - BALANCED ORACLE
def oracle_b_balanced(n):
    """
    Balanced function:
    f(x) = 1 XOR (x0 XOR x1 XOR ... XOR xn-1)
    """
    for i in range(n):
        qml.CNOT(wires=[i, n])

    qml.PauliX(wires=n)


# TEST PARTNER B ORACLES
def test_partner_b():

    def solve(oracle, n):

        dev = qml.device("default.qubit", wires=n + 1)

        @qml.qnode(dev)
        def circuit():

            qml.PauliX(wires=n)

            for i in range(n + 1):
                qml.Hadamard(wires=i)

            oracle(n)

            for i in range(n):
                qml.Hadamard(wires=i)

            return qml.probs(wires=range(n))

        p0 = float(circuit()[0])

        result = "CONSTANT" if np.isclose(p0, 1.0) else "BALANCED"

        return result, round(p0, 3)

    oracles = [
        ("Partner B Constant", oracle_b_const),
        ("Partner B Balanced", oracle_b_balanced)
    ]

    print("DEUTSCH ALGORITHM (n=1)")

    for name, fn in oracles:
        result, p0 = solve(fn, n=1)
        print(name, ":", result, "| P(0) =", p0)

    print("\nDEUTSCH-JOZSA ALGORITHM (n=3)")

    for name, fn in oracles:
        result, p0 = solve(fn, n=3)
        print(name, ":", result, "| P(000) =", p0)


if __name__ == "__main__":
    test_partner_b()
