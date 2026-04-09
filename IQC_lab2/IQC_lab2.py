import random
from math import gcd
from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer      
from qiskit.circuit.library import QFTGate


def mult_mod15_a2():
    qc = QuantumCircuit(4, name="a=2 mod 15")
    qc.ccx(0, 1, 2)   
    qc.cx(1, 3)      
    return qc

def mult_mod15_a4():
    qc = QuantumCircuit(4, name="a=4 mod 15")
    qc.cx(0, 1)
    qc.cx(0, 2)
    return qc

def mult_mod15_a7():
    qc = QuantumCircuit(4, name="a=7 mod 15")
    qc.cx(0, 2)
    qc.cx(1, 3)
    return qc


def order_finding(a, N, n_qubits = 8):
    qc = QuantumCircuit(n_qubits + 4, n_qubits)
    qc.h(range(n_qubits))
    qc.x(n_qubits)

    for q in range(n_qubits):

      if a == 2:
        gate = mult_mod15_a2()

      elif a == 4:
        gate = mult_mod15_a4()

      elif a == 7:
        gate = mult_mod15_a7()

      qc.append(gate.control(),[q] + [i + n_qubits for i in range(4)])

    def qft_circuit(n):
         return QFTGate(num_qubits=n)

    qc.append(QFTGate(num_qubits=n_qubits).inverse(), range(n_qubits))
    qc.measure(range(n_qubits), range(n_qubits))

    sim = Aer.get_backend('qasm_simulator')
    tqc = transpile(qc, sim)
    result = sim.run(tqc, shots=1024).result()
    counts = result.get_counts()

    measured = max(counts, key=counts.get)

    for r in range(1, N):

        if pow(a, r, N) == 1:

          return r, counts
    return None, counts

    for r in range(1, 16):

        if pow(a, r, N) == 1:

           return r, counts

    return None, counts

N = 15
valid_numbers = [2, 4, 7]
numbers = random.sample(valid_numbers, 3)
for a in numbers:
    r, counts = order_finding(a, N)
    print(f"a = {a}, found order r = {r}")
    if r and r % 2 == 0:
        factor1 = gcd(a**(r//2)-1, N)
        factor2 = gcd(a**(r//2)+1, N)
        print(f"Factors: {factor1}, {factor2}")
    print("----")