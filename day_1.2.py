with open(r"C:\Users\cp\Desktop\AoC-25\inputs\input_1.txt") as source:
    inp = source.read()


def sol(x):
    inst = x.splitlines()
    count = 0
    pos = 50
    for i in inst:
        old_pos = pos
        if i[0] == 'R':
            pos += int(i[1:])
        elif i[0] =='L':
            pos -= int(i[1:])
        if (old_pos>0 and pos<0) or (old_pos<0 and pos>0) :
            count += 1
        if pos == 0:
            count += 1
        else:
            if pos < 0:
                count += (abs(pos) // 100)
                pos = pos%100
                if pos == 100:
                    pos = 0
            elif pos > 99:
                count += pos // 100
                pos = pos%100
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

test1 = '''L500'''


def test_sol():
    assert sol(test) == 6


def test_sol1():
    assert sol(test1) == 5


test_sol()
test_sol1()
print(sol(inp))
