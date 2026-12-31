"""Rebuild physical page pairs for the 104-page exercise, without opening a PDF."""
import csv
import sys


def compare_layouts():
    # Drawing numbers are stable identities. 51 and 52 are new at the end.
    old = {n: 4 + 2*n - 1 for n in range(1, 51)}
    revised = {n: 2*n - 1 for n in range(1, 53)}
    assert max(old.values()) + 1 == max(revised.values()) + 1 == 104
    assert (old[13], revised[13]) == (29, 25)
    assert sum(old[n] != revised[n] for n in old) == 50
    for n, page in revised.items():
        yield n, old.get(n), page, page + 1, "moved" if n in old else "inserted"


if __name__ == "__main__":
    output = csv.writer(sys.stdout, lineterminator="\n")
    output.writerow(["drawing", "before", "after", "blank_back", "status"])
    output.writerows(compare_layouts())
