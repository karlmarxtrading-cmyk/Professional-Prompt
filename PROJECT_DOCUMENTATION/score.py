def score(key, answers):
    if len(key) != len(answers):
        raise ValueError('jumlah jawaban tidak sama dengan kunci')
    return sum(a is not None and a == k for k, a in zip(key, answers))

assert score([2, 4, 6], [2, None, 7]) == 1
assert score([2, 4, 6], [2, 4, 6]) == 3
assert score([2, 4, 6], [None, None, None]) == 0
try:
    score([2], [])
except ValueError:
    pass
else:
    raise AssertionError('panjang tidak valid harus ditolak')
