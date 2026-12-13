import unittest


def get_comp(lst):
    values = list(set(lst))
    values.sort()
    d = dict()
    for i in range(len(values)):
        d[values[i]] = i

    #d[value]で圧縮,values[i]で展開
    return (d,values)

def get_rev(lst):
    #逆引き辞書
    #全ての要素が違うとき限定
    d = dict()
    for i in range(len(lst)):
        d[lst[i]] = i
    return d



def main():
    lst = list(map(int,input().split()))
    comp,exp = get_comp(lst)
    while True:
        i = input()
        if i == "q":
            break
        i = int(i)
        print(exp[i])





class Test(unittest.TestCase):
    def test_1(self):
        lst = [200,300,10]
        comp,exp = get_comp(lst)
        self.assertEqual(comp[200],1)
        self.assertEqual(exp[1],200)
    def test_2(self):
        lst = [200,300,200]
        comp,exp = get_comp(lst)
        self.assertEqual(comp[300],1)
        self.assertEqual(comp[200],0)
        self.assertEqual(exp[1],300)
    def test_3(self):
        lst = [200,300,10,50]
        rev = get_rev(lst)
        self.assertEqual(rev[200],0)
        self.assertEqual(rev[300],1)

unittest.main()