from math import comb, perm


def permutation(n: int, r: int) -> int | str:
    if r < 0 or n < 0:
        return "Counts must be non-negative integers."
    if r > n:
        return "r must be less than or equal to n."
    return perm(n, r)


def combination(n: int, r: int) -> int | str:
    if r < 0 or n < 0:
        return "Counts must be non-negative integers."
    if r > n:
        return "r must be less than or equal to n."
    return comb(n, r)


n = int(input("Enter total number of items (n): "))
r = int(input("Enter number of items to choose (r): "))

print(f"Permutations P({n}, {r}): {permutation(n, r)}")
print(f"Combinations C({n}, {r}): {combination(n, r)}")