# Bài 3 – Pharmacity Order Cleanup CLI

## 1. Input / Output và luồng xử lý

| Chức năng | Input | Output / xử lý |
|---|---|---|
| Xem | Danh sách đơn | In từng mã, trạng thái, số tiền; thông báo nếu rỗng |
| Nhận | Mã PC + 4 chữ số, số nguyên dương | Chuẩn hóa mã, kiểm tra, thêm cuối với trạng thái MOI; dữ liệu sai không thay đổi list |
| Hủy | Mã đơn | Đổi mọi đơn MOI cùng mã thành HUY; trả số đơn đổi; nếu không có hoặc đã hủy hết thì báo lỗi |
| Bỏ hủy | List | Dồn đơn MOI, xóa đuôi, trả số đơn bỏ |
| Gộp | List | Giữ đơn đầu mỗi nhóm cùng mã liên tiếp, trả số đơn bỏ |
| Đảo | List | Đổi chỗ hai đầu rồi tiến vào giữa |
| Thoát | 5 | Kết thúc vòng lặp |

Luồng: tạo dữ liệu mẫu → in menu → đọc lựa chọn → kiểm tra và thực hiện → quay lại menu, trừ lựa chọn 5. Menu chính/phụ sai được thông báo và quay lại menu chính. Hàm nghiệp vụ không nhập xuất.

## 2. Chạy tay compact

Dữ liệu tự dựng theo mô tả đề (không có file mẫu gốc). Ký hiệu A=PC1001, B=PC1002 (HUY), C=PC1003, D=PC1004 (HUY), E=PC1005, F=PC1006. Các đơn còn lại đều MOI. Ban đầu write=0, assignments=0. Chỉ đếm phép gán thực sự vào list, bỏ qua tự gán.

| read | write trước → sau | List sau bước | Tổng gán |
|---:|---|---|---:|
|0|0→1|A B C C C D E E F|0|
|1|1→1|A B C C C D E E F|0|
|2|1→2|A C C C C D E E F|1|
|3|2→3|A C C C C D E E F|2|
|4|3→4|A C C C C D E E F|3|
|5|4→4|A C C C C D E E F|3|
|6|4→5|A C C C E D E E F|4|
|7|5→6|A C C C E E E E F|5|
|8|6→7|A C C C E E F E F|6|

compact trả (7, 6). Phần hợp lệ là 7 phần tử đầu; drop_cancelled xóa đuôi một lần, còn A C C C E E F.

Bất biến: trước mỗi bước, đoạn [0, write) chứa đúng các đơn MOI đã đọc theo thứ tự ban đầu; write không vượt read nên không ghi đè dữ liệu chưa đọc.

## 3. Độ phức tạp

- remove trong vòng lặp: mỗi lần tìm và xóa có thể tốn O(n), dịch tối đa n-1 phần tử. Với n/2 đơn hủy ở đầu, tổng số phần tử dịch là (n-1)+(n-2)+...+(n-n/2), tức O(n²). Với n=200.000, trường hợp này dịch 14.999.950.000 phần tử. Duyệt trực tiếp đồng thời xóa còn có thể bỏ sót đơn.
- compact: đọc n phần tử, tối đa n phép gán, O(n) thời gian và O(1) biến phụ. Không tạo list kết quả mới.
- del orders[k:] xóa đoạn cuối một lần, không phải dịch các phần tử còn giữ; xử lý giải phóng tham chiếu mất O(n-k). Tổng vẫn O(n). CPython có thể dùng bộ nhớ tạm nội bộ khi xóa lát cắt; thuật toán không tự cấp phát list phụ.
- merge_duplicates: O(n), dùng chỉ số đọc/ghi, so với mã cuối đã giữ. A B A không bị gộp. Giữ nguyên cả trạng thái và số tiền của đơn đầu nhóm.
- reverse_in_place: tối đa floor(n/2) lần đổi chỗ, O(n) thời gian, O(1) bộ nhớ phụ.

## 4. Bẫy và kiểm thử

List rỗng hoặc một phần tử không lỗi. Đơn hủy bị bỏ nhưng thứ tự đơn mới không đổi. Kiểm tra 200.000 đơn xen kẽ trạng thái, bỏ đúng 100.000 đơn trong dưới 2 giây trên môi trường thử nghiệm. Mã sai, tiền sai, mã không có/đã hủy, lựa chọn sai đều không làm chương trình dừng. Kiểm thử CLI chạy bằng subprocess.

Chạy `python main.py` để sử dụng và `python kiem_tra.py` để kiểm thử. Bộ kiểm thử được tự xây dựng vì đề không đính kèm bộ kiểm tra gốc. Các thông báo không xuất hiện nguyên văn trong đề được đặt theo nghĩa tương ứng; chữ ký hàm chưa được cung cấp được tự xác định.
