import math

raw: str = ""

with open("./input.txt", "r", encoding="utf-8") as file:
    for line in file:
        raw += line

ranges = raw.split(",")

dup_sequences: set[str] = set()
part2_sequences = set()

for r in ranges:
    pieces = r.split("-")
    if len(pieces) != 2:
        raise Exception("Got an invalid range value")

    start = int(pieces[0])
    end = int(pieces[1])

    # print(f'Start {start}, End {end}')

    for i in range(start, end + 1):
        istr = str(i)
        istr_len = len(istr)

        # end_first = math.floor(istr_len / 2)
        # first = istr[0:end_first]
        # second = istr[end_first:istr_len]
        # print(f'first {first} second {second}')
        # if first == second:
        #   dup_sequences.add(istr)

        for j in range(1, istr_len // 2 + 1):
            if istr_len % j != 0:
                continue

            sub = istr[0:j]

            occurences = istr.count(sub)
            if occurences > 1 and (occurences * len(sub) == len(istr)):
                part2_sequences.add(istr)
                print(f"found {sub} in {istr} {occurences} times")
                break

running_total = 0
part2_total = 0
for seq in dup_sequences:
    running_total += int(seq)
for s in part2_sequences:
    part2_total += int(s)

print(running_total)
print(part2_total)
