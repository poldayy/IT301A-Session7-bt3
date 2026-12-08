import re


def make_orders():
    return [['PC1001','MOI',120000], ['PC1002','HUY',80000],
            ['PC1003','MOI',150000], ['PC1003','MOI',150000],
            ['PC1003','MOI',150000], ['PC1004','HUY',90000],
            ['PC1005','MOI',200000], ['PC1005','MOI',200000],
            ['PC1006','MOI',110000]]


def valid_code(code):
    return re.fullmatch(r'PC[0-9]{4}', code.strip().upper()) is not None


def add_order(orders, code, amount):
    code = code.strip().upper()
    if not valid_code(code) or type(amount) is not int or amount <= 0:
        return False
    orders.append([code, 'MOI', amount])
    return True


def cancel_order(orders, code):
    code = code.strip().upper()
    count = 0
    for order in orders:
        if order[0] == code and order[1] == 'MOI':
            order[1] = 'HUY'
            count += 1
    return count


def compact(orders):
    """Dồn đơn mới; trả về (số đơn giữ lại, số lần gán vào list)."""
    write = assignments = 0
    for read in range(len(orders)):
        if orders[read][1] == 'MOI':
            if write != read:
                orders[write] = orders[read]
                assignments += 1
            write += 1
    return write, assignments


def drop_cancelled(orders):
    old_size = len(orders)
    kept, _ = compact(orders)
    del orders[kept:]
    return old_size - kept


def merge_duplicates(orders):
    old_size = len(orders)
    write = 0
    for read in range(old_size):
        if write == 0 or orders[read][0] != orders[write - 1][0]:
            if write != read:
                orders[write] = orders[read]
            write += 1
    del orders[write:]
    return old_size - write


def reverse_in_place(orders):
    left, right = 0, len(orders) - 1
    while left < right:
        orders[left], orders[right] = orders[right], orders[left]
        left += 1
        right -= 1
