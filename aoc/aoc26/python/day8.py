import math

def expand(input, n):
    return input + ''.join(reversed(input[n-1:n-1+n]))


def part1(seed, start, length):
    pwd = seed
    n = 1
    while len(pwd) < start + length:
        pwd = expand(pwd, n)
        n += 1
    print (pwd[start-1: start-1+length])

part1('abcde', 60, 8)
part1('wfcvhqpj', 1673, 16)

def part2(seed, start, length):
    start += 100000000000000
    seed_len = len(seed)

    def char_at_pos(i):
        while (m := i - seed_len) >= 0:
            n = (-1 + math.isqrt(1 + 8 * m)) // 2
            i = n * (n + 5) // 2 - m
        return seed[i]

    return "".join(char_at_pos(i) for i in range(start - 1, start - 1 + length))

print(part2('abcde', 60, 8))
print(part2('wfcvhqpj', 1673, 16))
