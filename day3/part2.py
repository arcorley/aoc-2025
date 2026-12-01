def get_bank_voltage(bank: str) -> int:
    s_val, s_idx = -1, -1
    # account for 12 numbers required
    i = len(bank) - 12

    while i >= 0:
        curr = int(bank[i])
        if curr >= s_val:
            s_val = curr
            s_idx = i

        i -= 1

    vals: list[tuple[int, int]] = []
    vals.append((s_idx, s_val))

    while len(vals) < 12:
        last_selected = vals[-1]
        e_val, e_idx = -1, -1
        for j in range(last_selected[0] + 1, len(bank) - (12 - len(vals)) + 1):
            curr = int(bank[j])
            if curr > e_val:
                e_val = curr
                e_idx = j

        vals.append((e_idx, e_val))

    print(f"Bank value: {bank}")
    print(f"Vals: {vals}")

    combined = ""
    for f in vals:
        combined += str(f[1])

    return int(combined)


with open("day3/input.txt", "r") as f:
    running = 0

    for l in f:
        line = l.strip()
        running += get_bank_voltage(line)

    print(f"Running total: {running}")
