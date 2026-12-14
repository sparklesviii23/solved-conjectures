"""Regenerate the two weighted graph tables in RootedTable.lean."""
from pathlib import Path
from comb_ladder_01_root import prove, q1, q2


def quoted(xs):
    return '"' + ' '.join(str(x) for x in xs) + '"'


def export(t, cert):
    size, edges, targets, d = cert
    return '\n'.join((
        f'def pot{t} : Array Int := ints {quoted(d.get(i, 0) for i in range(size))}',
        f'def live{t} : Array Bool := bits {quoted(1 if i in d else 0 for i in range(size))}',
        f'def trans{t} : Array (Nat × Nat × Int) := triples {quoted(x for row in edges for x in row)}',
        f'def targets{t} : Array Nat := (ints {quoted(targets)}).map Int.toNat',
        f'theorem audit{t} : check pot{t} live{t} trans{t} targets{t} = true := by native_decide',
        f'#print axioms audit{t}', ''))


if __name__ == '__main__':
    source = Path('RootedTable.lean').read_text()
    head = source.split('-- BEGIN GENERATED\n', 1)[0]
    Path('RootedTable.lean').write_text(head + '-- BEGIN GENERATED\n' +
        export(1, prove(q1, 1)) + export(2, prove(q2, 2)) + 'end LadderRootedTable\n')
