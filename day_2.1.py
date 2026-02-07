with open(r"C:\Users\cp\Desktop\AoC-25\inputs\input_2.txt") as source:
    inp = source.read()

def sol(x):
    x = x.replace("\n", "")
    inst = x.split(",")
    ans = 0
    for i in inst:
        a,b = i.split("-")
        n_ans = 0
        if len(a)%2 == 0 and len(b)%2 == 0:
            d = a[:len(a) // 2]
            e = b[:len(b) // 2]
            if d == e:
                g = int(str(d)*2)
                if (int(a) <= g) and (g <= int(b)):
                    n_ans = g
            else:
                a_ans = 0
                for f in range(int(d), int(e)+1):
                    g = int(str(f)*2)
                    if (int(a) <= g) and (g <= int(b)):
                        a_ans += g
                n_ans += a_ans
        elif (len(a)%2 == 0 and len(b)%2 == 1) or (len(a)%2 == 1 and len(b)%2 == 0):
            check = 0
            if len(a)%2 == 0:
                check = int(a[:len(a)//2]*2)
            elif len(b)%2 == 0:
                check = int(b[:len(b) // 2] * 2)
            if (int(a) <= check) and (check <= int(b)):
                n_ans += check
        else:
            if len(a)%2 == 1 and len(a)//2 != len(b)//2:
                b_ans = 0
                for z in range(int("1"+"0"*int(((len(a)//2)/2))), int("1"+"0"*int((((len(b)//2)+1)/2)))):
                    zz = int(str(z)*2)
                    if (int(a) <= zz) and (zz <= int(b)):
                        b_ans += zz
                n_ans += b_ans
            elif
        ans += n_ans
    return ans

test = '''11-22,95-115,998-1012,1188511880-1188511890,222220-222224,
1698522-1698528,446443-446449,38593856-38593862,565653-565659,
824824821-824824827,2121212118-2121212124'''

test2 = '''11-45'''

test3 = '''9-100'''

test4 = '''10-100'''

def test_sol():
    assert sol(test) == 1227775554

def test_sol2():
    assert sol(test2) == 110

def test_sol3():
    assert sol(test3) == 495

def test_sol4():
    assert sol(test4) == 495

test_sol()
test_sol2()
test_sol3()
test_sol4()
print(sol(inp))

