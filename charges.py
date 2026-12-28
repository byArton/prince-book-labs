"""python3 charges.py で、伝票を一枚加えた前後の結果を比べる。"""
charges = [18, 25, 12]
print(len(charges))
print(sum(charges))
charges.append(0)
print(len(charges))
print(sum(charges))
if (len(charges), sum(charges)) != (4, 55):
    raise AssertionError("台数と合計を確認してください")
