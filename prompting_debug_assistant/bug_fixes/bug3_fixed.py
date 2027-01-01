#!/usr/bin/python3
def average(scores):
    total = 0
    for score in scores:
        total += score
    return total / len(scores)


def report(students):
    """Print each student's average; students with no scores show 'N/A'."""
    for name, scores in students.items():
        result = f"{average(scores):.1f}" if scores else "N/A"
        print(f"{name}: {result}")


if __name__ == "__main__":
    report({
        "Aysel": [90, 85, 77],
        "Murad": [],
        "Lala": [68, 94],
    })
