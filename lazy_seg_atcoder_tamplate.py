#参考　https://qiita.com/hyouchun/items/9fc32e3d8bdd9c59e3f6

from atcoder.lazysegtree import LazySegTree
INF = 1 << 63

#取得：区間最小
#操作：区間加算　の遅延セグメント木

#取得の関数
def op(ele1, ele2):
    return min(ele1, ele2)

#操作の関数
def mapping(func, ele):
    return func + ele

#操作（遅延伝播）の関数
def composition(func_upper, func_lower):
    return func_upper + func_lower

#取得の単位元
e = INF

id_ = 0

lst = [1,2,3]

seg = LazySegTree(op, e, mapping, composition, id_, lst)



#半開区間　[0,3)に10を加算する
seg.apply(0,3,10)
#for i in range(3):
#    print(seg.get(i))
# [0,3)の結果を取得する
ans = seg.prod(0,3)
print(ans)

#seg.get(i) i の値を取得
#seg.put(i,x),iの値をxに設定