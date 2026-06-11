facts = ["A"]
rules = { "B": ["A"],    "C": ["B"],    "D": ["A", "C"] }
def forward_chaining():
    inferred = set(facts)
    added = True
    while added:
        added = False
        for head, body in rules.items():
            if head not in inferred and all(f in inferred for f in body):
                inferred.add(head)
                added = True
    return inferred

def backward_chaining(goal, inferred=None):
    if inferred is None:
        inferred = set()
    if goal in facts:
        return True
    if goal in inferred:
        return False
    inferred.add(goal)
    if goal not in rules:
        return False
    return all(backward_chaining(premise, inferred) for premise in rules[goal])

print("Forward Chaining Result:", forward_chaining())
print("Backward Chaining D?", backward_chaining("D"))
