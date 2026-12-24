def check_requirements(rows):
    """Проверить структуру и уникальность, вернуть номера с ошибками."""
    seen = set()
    errors = []
    for line, row in enumerate(rows, 1):
        key = row.get("id", "")
        if (not key or key in seen or row.get("kind") not in
                ("F", "U", "R", "P", "S", "+") or
                not row.get("text", "").strip() or
                not row.get("test", "").strip()):
            errors.append(line)
        seen.add(key)
    return errors


if __name__ == "__main__":
    good = dict(id="P1", kind="P", text="p95 <= 2 s", test="Load")
    assert check_requirements([good]) == []
    print(check_requirements([good, good, {}, dict(good, id="S", test="")]))
