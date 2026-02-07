with open(r"C:\Users\cp\Desktop\AoC-25\inputs\input_1.txt") as source:
    inp = source.read()


def sol(x):
    inst = x.splitlines()
    count = 0
    pos = 50
    for i in inst:
        if i[0] == 'R':
            pos += int(i[1:])
        elif i[0] =='L':
            pos -= int(i[1:])
        if pos < 0:
            pos = 100 + pos%100
            if pos == 100:
                pos = 0
        elif pos > 99:
            pos = pos%100
        if pos == 0:
            count += 1
    return count

test = '''L68
L30
R48
L5
R60
L55
L1
L99
R14
L82'''

def test_sol():
    assert sol(test) == 3

test_sol()
print(sol(inp))