from don_thuoc import (make_orders, valid_code, add_order, cancel_order,
                       drop_cancelled, merge_duplicates, reverse_in_place)


def main():
    orders = make_orders()
    while True:
        print('\n===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====')
        print('1. Xem danh sách đơn\n2. Nhận đơn\n3. Hủy đơn\n4. Dọn danh sách\n5. Thoát')
        choice = input('Chọn chức năng (1-5): ').strip()
        if choice == '1':
            if not orders:
                print('Danh sách đơn rỗng.')
            for code, status, amount in orders:
                print(f'{code} | {status} | {amount} đồng')
        elif choice == '2':
            code = input('Mã đơn: ').strip().upper()
            if not valid_code(code):
                print('Mã đơn không hợp lệ.')
                continue
            try:
                amount = int(input('Số tiền: '))
                if amount <= 0:
                    raise ValueError
            except ValueError:
                print('Số tiền phải là số nguyên dương.')
                continue
            add_order(orders, code, amount)
            print('Đã nhận đơn.')
        elif choice == '3':
            code = input('Mã đơn: ').strip().upper()
            if not valid_code(code):
                print('Mã đơn không hợp lệ.')
                continue
            count = cancel_order(orders, code)
            print(f'Đã hủy {count} đơn.' if count else 'Không tìm thấy đơn đang MOI.')
        elif choice == '4':
            print('1. Bỏ đơn hủy  2. Gộp đơn trùng liền nhau  3. Đảo thứ tự')
            action = input('Chọn thao tác: ').strip()
            if action == '1':
                count = drop_cancelled(orders)
                print(f'Đã bỏ {count} đơn hủy. Còn {len(orders)} đơn.')
            elif action == '2':
                count = merge_duplicates(orders)
                print(f'Đã gộp {count} đơn trùng. Còn {len(orders)} đơn.')
            elif action == '3':
                reverse_in_place(orders)
                print('Đã đảo thứ tự danh sách.')
            else:
                print('Thao tác không hợp lệ.')
        elif choice == '5':
            print('Tạm biệt!')
            break
        else:
            print('Chức năng không hợp lệ.')


if __name__ == '__main__':
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print('\nTạm biệt!')
