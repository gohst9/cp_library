import unittest




def rolling_range(s,l,mod):
    #s　始点
    #l　長さ
    ans = []
    if s + l <= mod:
        #半開区間
        ans.append((s,s+l))
        return ans

    ans.append((s,mod))
    rem = (s+l)%mod
    ans.append((0,rem))
    return ans



class Test(unittest.TestCase):
    def test_1(self):
        s = 0
        l = 5
        mod = 6
        exp = [(0,5)]
        ans = rolling_range(s,l,mod)
        self.assertEqual(ans,exp)

    def test_2(self):
        s = 3
        l = 5
        mod = 6
        exp = [(3,6),(0,2)]
        ans = rolling_range(s,l,mod)
        self.assertEqual(ans,exp)

    def test_3(self):
        s = 4
        l = 3
        mod = 5
        exp = [(4,5),(0,2)]
        ans = rolling_range(s,l,mod)
        self.assertEqual(ans,exp)
unittest.main()