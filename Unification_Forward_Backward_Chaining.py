# PART 1: FORWARD CHAINING

print("\n========== FORWARD CHAINING ==========")

# Rules:
# R1: If a person has cough and fever, they may have flu.
#     cough(x) AND fever(x) -> flu(x)
#
# R2: If a person has infection, they have fever.
#     infection(x) -> fever(x)
#
# R3: If a person has sore throat, they have cough.
#     sorethroat(x) -> cough(x)

rules = [
    (["cough", "fever"], "flu"),
    (["infection"], "fever"),
    (["sorethroat"], "cough")
]

# Initial facts
facts = [
    ("infection", "Ravi"),
    ("sorethroat", "Ravi")
]

print("Initial Facts:")
for fact in facts:
    print(fact[0] + "(" + fact[1] + ")")

# Forward chaining algorithm
changed = True

while changed:
    changed = False

    for conditions, conclusion in rules:

        for person in set(f[1] for f in facts):

            # Check whether all conditions are satisfied
            if all((condition, person) in facts
                   for condition in conditions):

                new_fact = (conclusion, person)

                # Add only if fact is not already present
                if new_fact not in facts:
                    facts.append(new_fact)
                    print("Derived:", conclusion + "(" + person + ")")
                    changed = True

print("\nFinal Knowledge Base:")
for fact in facts:
    print(fact[0] + "(" + fact[1] + ")")

print("\nGoal: flu(Ravi)")

if ("flu", "Ravi") in facts:
    print("Goal Proved: flu(Ravi)")
else:
    print("Goal Cannot Be Proved")


# PART 2: BACKWARD CHAINING

print("\n========== BACKWARD CHAINING ==========")

# Same rules and initial facts

def backward_chaining(goal, facts, rules, visited=None):

    if visited is None:
        visited = set()

    print("Trying to prove:", goal[0] + "(" + goal[1] + ")")

    # If goal is already a known fact
    if goal in facts:
        print("Fact found:", goal[0] + "(" + goal[1] + ")")
        return True

    # Avoid infinite recursion
    if goal in visited:
        return False

    visited = visited | {goal}

    # Find rules that can prove the goal
    for conditions, conclusion in rules:

        if conclusion == goal[0]:

            print("Applying rule:", conditions, "->", conclusion)

            all_proved = True

            # Prove every condition recursively
            for condition in conditions:

                subgoal = (condition, goal[1])

                if not backward_chaining(
                    subgoal, facts, rules, visited
                ):
                    all_proved = False
                    break

            if all_proved:
                print("Proved:", goal[0] + "(" + goal[1] + ")")
                return True

    print("Cannot prove:", goal[0] + "(" + goal[1] + ")")
    return False


goal = ("flu", "Ravi")

result = backward_chaining(goal, facts[:2], rules)

print("\nFinal Result:")

if result:
    print("Goal Proved: flu(Ravi)")
else:
    print("Goal Cannot Be Proved")


# PART 3: UNIFICATION

print("\n========== UNIFICATION ==========")


# Check whether a term is a variable
def is_variable(term):
    return isinstance(term, str) and term.startswith("?")


# Apply existing substitutions to a term
def apply_substitution(term, substitution):

    if is_variable(term) and term in substitution:
        return apply_substitution(
            substitution[term], substitution
        )

    if isinstance(term, tuple):
        return tuple(
            apply_substitution(x, substitution) for x in term
        )

    return term


# Occurs check
def occurs(variable, term, substitution):

    term = apply_substitution(term, substitution)

    if variable == term:
        return True

    if isinstance(term, tuple):
        return any(
            occurs(variable, x, substitution) for x in term
        )

    return False


# Unify two terms
def unify(x, y, substitution=None):

    if substitution is None:
        substitution = {}

    x = apply_substitution(x, substitution)
    y = apply_substitution(y, substitution)

    # Same terms
    if x == y:
        return substitution

    # Variable substitution
    if is_variable(x):

        if occurs(x, y, substitution):
            return None

        substitution[x] = y
        return substitution

    if is_variable(y):

        if occurs(y, x, substitution):
            return None

        substitution[y] = x
        return substitution

    # Unify compound terms
    if isinstance(x, tuple) and isinstance(y, tuple):

        if len(x) != len(y):
            return None

        for a, b in zip(x, y):
            substitution = unify(a, b, substitution)

            if substitution is None:
                return None

        return substitution

    return None


# Display unification result
def show_unification(num, x, y):

    print("\nExample", num)
    print("Expression 1:", x)
    print("Expression 2:", y)

    result = unify(x, y)

    if result is None:
        print("Not Unifiable")
    else:
        print("Substitution:", result)


# Example 1:
# Knows(x, y) + Knows(Ram, Sita)

show_unification(
    1,
    ("Knows", "?x", "?y"),
    ("Knows", "Ram", "Sita")
)


# Example 2:
# P(f(x), y) + P(f(Ram), Sita)

show_unification(
    2,
    ("P", ("f", "?x"), "?y"),
    ("P", ("f", "Ram"), "Sita")
)


# Example 3:
# P(x, x) + P(Ram, y)

show_unification(
    3,
    ("P", "?x", "?x"),
    ("P", "Ram", "?y")
)


# Example 4:
# P(f(x), g(y)) + P(f(Ram), g(Sita))

show_unification(
    4,
    ("P", ("f", "?x"), ("g", "?y")),
    ("P", ("f", "Ram"), ("g", "Sita"))
)


# Example 5:
# P(x) + P(f(x))
# Cannot unify because of occurs check

show_unification(
    5,
    ("P", "?x"),
    ("P", ("f", "?x"))
)

print("\n========== PROGRAM FINISHED ==========")
