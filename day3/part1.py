def get_bank_voltage(bank: str) -> int:
    s_val, s_idx, e_val, e_idx = -1, -1, -1, -1
    # start at the second to last number
    i = len(bank) - 2

    while i >= 0:
        curr = int(bank[i])
        if curr >= s_val:
            s_val = curr
            s_idx = i

        i -= 1

    for j in range(s_idx + 1, len(bank)):
        curr = int(bank[j])
        if curr > e_val:
            e_val = curr
            e_idx = j

    combined = bank[s_idx] + str(e_val)

    print(f"Bank value: {bank}")
    print(
        f"Start idx: {s_idx}, Start val: {s_val}, End idx: {e_idx}, End val: {e_val}, Combined: {combined}"
    )

    return int(combined)


with open("day3/input.txt", "r") as f:
    running = 0

    for l in f:
        line = l.strip()
        running += get_bank_voltage(line)

    print(f"Running total: {running}")
