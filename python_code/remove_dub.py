def find_duplicates(items):
    """Return a set of duplicate items and a set of unique items from the list."""
    seen = set()
    duplicates = set()
    for item in items:
        if item in seen:
            duplicates.add(item)
        else:
            seen.add(item)
    return duplicates, seen


def main():
    values = [1, 2, 3, 2, 1, 2, 34]
    duplicates, unique = find_duplicates(values)
    print(duplicates)
    print(unique)


if __name__ == "__main__":
    main()