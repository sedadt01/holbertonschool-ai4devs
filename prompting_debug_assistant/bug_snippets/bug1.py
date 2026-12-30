#!/usr/bin/python3
def last_n_items(items, n):
    """Return the last n items of a list, in their original order."""
    if n <= 0:
        return []
    if n > len(items):
        n = len(items)
    start = len(items) - n - 1
    return items[start:]


if __name__ == "__main__":
    letters = ["a", "b", "c", "d", "e"]
    print(last_n_items(letters, 2))
    print(last_n_items(letters, 5))
