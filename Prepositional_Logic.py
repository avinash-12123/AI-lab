from itertools import product

def implication(p, q):
    return (not p) or q

def biconditional(p, q):
    return p == q

print("Q2(a) - TRUTH TABLE")
print("-" * 90)

print("P\tQ\tNOT P\tP AND Q\tP OR Q\tP -> Q\tQ -> P\tP <-> Q")

for p, q in product([True, False], repeat=2):

    print(
        f"{p}\t{q}\t{not p}\t"
        f"{p and q}\t{p or q}\t"
        f"{implication(p, q)}\t"
        f"{implication(q, p)}\t"
        f"{biconditional(p, q)}"
    )

def check_entailment(symbols, premises, query):

    models = list(product([True, False], repeat=len(symbols)))

    entailment = True

    print("\nChecking all possible models:")

    for model in models:

        values = dict(zip(symbols, model))

        kb_true = all(p(values) for p in premises)

        query_true = query(values)

        print(values, "KB:", kb_true, "Query:", query_true)

        if kb_true and not query_true:
            entailment = False

    return entailment


print("\n\nQ2(b) - RAIN AND ACCIDENTS")
print("-" * 50)

# Propositional symbols:
# R = It is raining
# W = Road becomes wet
# A = Accidents may occur

# Knowledge Base:
# 1. R -> W
# 2. W -> A
# 3. R

premises_b = [

    lambda v: implication(v['R'], v['W']),

    lambda v: implication(v['W'], v['A']),

    lambda v: v['R']

]

# Query: A (Accidents may occur)

query_b = lambda v: v['A']

result_b = check_entailment(
    ['R', 'W', 'A'],
    premises_b,
    query_b
)

if result_b:
    print("\nConclusion: Accidents may occur.")
    print("Knowledge Base entails A.")
else:
    print("\nConclusion: Accidents may not be proven.")


# Q2(c) - STUDENT GETS A DEGREE

print("\n\nQ2(c) - STUDENT GETS A DEGREE")
print("-" * 50)

# Propositional symbols:
# S = Student studies
# P = Student passes the exam
# D = Student gets a degree

# Knowledge Base:
# 1. S -> P
# 2. P -> D
# 3. S

premises_c = [

    lambda v: implication(v['S'], v['P']),

    lambda v: implication(v['P'], v['D']),

    lambda v: v['S']

]

# Query: D (Student gets a degree)

query_c = lambda v: v['D']

result_c = check_entailment(
    ['S', 'P', 'D'],
    premises_c,
    query_c
)

if result_c:
    print("\nConclusion: Student gets a degree.")
    print("Knowledge Base entails D.")
else:
    print("\nConclusion: Student getting a degree cannot be proven.")
