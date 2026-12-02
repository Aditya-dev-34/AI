def match(pattern, fact, bindings):
    if pattern[0] != fact[0] or len(pattern) != len(fact):
        return None
    result = bindings.copy()
    for a, b in zip(pattern[1:], fact[1:]):
        if a.startswith('?'):
            if a in result and result[a] != b:
                return None
            result[a] = b
        elif a != b:
            return None
    return result

def find_matches(premises, known, bindings=None, supports=()):
    if bindings is None:
        bindings = {}
    if not premises:
        yield bindings, supports
        return
    for fact in sorted(known):
        updated = match(premises[0], fact, bindings)
        if updated is not None:
            yield from find_matches(premises[1:], known, updated,
                                    supports + (fact,))

def instantiate(pattern, bindings):
    return tuple(bindings.get(x, x) for x in pattern)

def show(atom):
    return atom[0] + '(' + ', '.join(atom[1:]) + ')'

def forward_chain(facts, rules, query):
    known = set(facts)
    print('Initial facts:')
    for fact in sorted(known):
        print(show(fact))
    while True:
        if query in known:
            print('PROVED:', show(query))
            return True
        new = set()
        for premises, conclusion in rules:
            for subst, support in find_matches(premises, known):
                derived = instantiate(conclusion, subst)
                if derived not in known and derived not in new:
                    new.add(derived)
                    print('Derived', show(derived), 'using',
                          ', '.join(map(show, support)))
        if not new:
            return False
        known.update(new)

facts = [
    ('American', 'Robert'),
    ('Enemy', 'A', 'America'),
    ('Owns', 'A', 'T1'),
    ('Missile', 'T1')
]
rules = [
    ([('Missile', '?x')], ('Weapon', '?x')),
    ([('Enemy', '?x', 'America')], ('Hostile', '?x')),
    ([('Missile', '?x'), ('Owns', 'A', '?x')], ('Sells', 'Robert', '?x', 'A')),
    ([('American', '?p'), ('Weapon', '?q'), ('Sells', '?p', '?q', '?r'),
      ('Hostile', '?r')], ('Criminal', '?p'))
]

if __name__ == '__main__':
    forward_chain(facts, rules, ('Criminal', 'Robert'))
