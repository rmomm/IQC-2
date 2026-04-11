import random
from math import gcd
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.circuit.library import QFTGate



def mult_mod15_a2():
    qc = QuantumCircuit(4)
    qc.ccx(0, 1, 2)
    qc.cx(1, 3)
    return qc

def mult_mod15_a4():
    qc = QuantumCircuit(4)
    qc.cx(0, 1)
    qc.cx(0, 2)
    return qc

def mult_mod15_a7():
    qc = QuantumCircuit(4)
    qc.cx(0, 2)
    qc.cx(1, 3)
    return qc


def order_finding(a, N, n_qubits=4):
    qc = QuantumCircuit(n_qubits + 4, n_qubits)
    qc.h(range(n_qubits))    
    qc.x(n_qubits)         

    if a == 2:
        gate = mult_mod15_a2()
    elif a == 4:
        gate = mult_mod15_a4()
    elif a == 7:
        gate = mult_mod15_a7()
    else:
        raise ValueError("Error")

    qc.compose(gate, qubits=range(n_qubits, n_qubits + 4), inplace=True)

    qc.append(QFTGate(n_qubits).inverse(), range(n_qubits))

    qc.measure(range(n_qubits), range(n_qubits))


    sim = AerSimulator()
    tqc = transpile(qc, sim)
    result = sim.run(tqc, shots=1024).result()
    counts = result.get_counts()


    for r in range(1, N):
        if pow(a, r, N) == 1:
            return r, counts

    return None, counts


N = 15
valid_numbers = [2, 4, 7]
numbers = random.sample(valid_numbers, 3)

for a in numbers:
    r, counts = order_finding(a, N)
    print(f"a = {a}, found order r = {r}")
    print(f"Counts: {counts}")
    if r and r % 2 == 0:
        factor1 = gcd(a**(r//2)-1, N)
        factor2 = gcd(a**(r//2)+1, N)
        print(f"Factors: {factor1}, {factor2}")
    print("----")