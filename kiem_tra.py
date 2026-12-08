import subprocess
import sys
import time
from don_thuoc import *


def test():
    a = make_orders()
    assert compact(a) == (7, 6)
    print('1. compact: OK')
    a = make_orders(); expected = [x for x in a if x[1] == 'MOI']; identity = id(a)
    assert drop_cancelled(a) == 2 and a == expected and id(a) == identity
    print('2. drop_cancelled: OK')
    a = make_orders(); assert merge_duplicates(a) == 3 and len(a) == 6
    b = [['A','MOI',1],['B','MOI',2],['A','MOI',3]]
    assert merge_duplicates(b) == 0
    print('3. merge_duplicates: OK')
    expected = list(reversed(a)); reverse_in_place(a); assert a == expected
    print('4. reverse_in_place: OK')
    for a in ([], [['A','MOI',1]]):
        expected = a.copy(); assert drop_cancelled(a) == merge_duplicates(a) == 0
        reverse_in_place(a); assert a == expected
    assert not add_order(a,'bad',1) and not add_order(a,'PC1234',0)
    print('5. Edge cases: OK')
    a = [['PC1001', 'MOI' if i % 2 else 'HUY', 1] for i in range(200000)]
    start = time.perf_counter(); assert drop_cancelled(a) == 100000
    elapsed = time.perf_counter() - start; assert elapsed < 2
    print(f'6. Performance: OK ({elapsed:.4f}s)')
    p = subprocess.run([sys.executable,'main.py'], input='4\n2\n3\npc1005\n4\n1\n2\nbad\n2\nPC1234\nabc\n3\nPC9999\n4\n9\n9\n5\n', text=True, capture_output=True, encoding='utf-8', env={**__import__('os').environ,'PYTHONIOENCODING':'utf-8'})
    assert p.returncode == 0, p.stderr
    for msg in ['Đã gộp 3 đơn trùng. Còn 6 đơn.', 'Đã hủy 1 đơn.', 'Đã bỏ 3 đơn hủy. Còn 3 đơn.', 'Mã đơn không hợp lệ.', 'Số tiền phải là số nguyên dương.', 'Không tìm thấy đơn đang MOI.', 'Thao tác không hợp lệ.', 'Chức năng không hợp lệ.', 'Tạm biệt!']:
        assert msg in p.stdout, msg
    print('7. CLI: OK')


if __name__ == '__main__':
    test()
