# Phân tích và thiết kế: kho sách Fahasa

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 |Không cần nhập thêm |In từng đầu sách và dòng tổng |Kho rỗng: Thông báo đang trống |
| 2 |Mã sách: str, giá bán: number, số lượng: number |mã đã có: in '...', cộng dồn và in '...'. Mã mới: thêm vào cuối và in '...' |số lượng/giá bán: âm, thập phân, chữ trống: Lỗi. Mã tên trống hoặc trùng khi thêm mới, in: Lỗi |
| 3 |Mã sách: str, số lượng bán: number |Trừ tồn kho và in thông báo bán thành công kèm số cuốn còn lại |Mã không có: LỖi... .Bán quá tốn: Lỗi... . SỐ lượng bán <= 0 hoặc sai định dạng: Lỗi... , |
| 4 |Không cần nhập thêm |in top3 tồn sách và tối đa 3 sách tồn cao nhất |Kho ít hơn 3 đầu sách: In đúng số đầu sách hiện có mà không báo lỗi |
| Menu |Lựa chọn chức năng: str |Chạy chức năng tương ứng |Nhập ngoài 1-5 in lựa chọn không hợp lệ và hỏi lại |

## 2. Luồng chương trình
<!-- 1. Khởi tạo danh sách kho sách mẫu ban đầu bằng hàm make_books() -->
<!-- 2. Bắt đầu vòng lặp vô hạn để hiển thị menu 5 chức năng và nhập lựa chọn -->
<!-- 3. Kiểm trả lựa chọn: 
    - Chọn 1: Duyệt danh sách kho để in từng đầu sách kèm số thứ tự, tính tổng số sách ban đầu, tổng số cuốn và giá trị tổng kho
    - CHọn 2: Nhập mã sách và chuẩn hóa in hoa nếu mã đã có trong kho thì hiển thị tồn hiện tại, nhập số lượng và cộng dồn nếu mã chưa có thì nhập tên sách, giá bán, số lượng và thêm mới vào cuối kho. 
    - CHọn 3: Nhập mã sách và số lượng cần bán, kiểm tra mã tồn tại, kiểm tra số lượng hợp lệ và không vượt quá tồn kho rồi trừ tồn
    - Chọn 4: Tạo bản sao danh sách đã sắp xếp giảm dần theo số lượng tồn và in ra tối đa 3 đầu sách đứng đầu
    - CHọn 5: In thông báo đóng sổ kho và thoát vòng lặp
    - Nhập sai: In thông báo nhắc nhập lại và quay lại bước 2
 -->

## 3. Top 3 và thứ tự của kho; bộ nhớ phụ
<!-- Nếu dùng phương thức 'books.sort(...)' sắp xếp trực tiếp tại chỗ trên danh sách kho, thứ tự nhập gốc của các đầu sách trong kho sẽ bị đảo lộn hoàn toàn sau khi xem thống kê, làm sai lệch thứ tự hiển thị ở chức năng 1 -->
<!-- Cách giải quyết:
    Sử dụng hàm 'sorted(...)' để tạo ra một danh sách bản sao mới đã sắp xếp mà vẫn giữ nguyên books gốc vì thuật toán sắp xếp của Python giữ tính ổn định, các đầu sách có số tồn bằng nhau tự động giữ đúng thứ tự xuất hiện ban đầu trong kho. Danh sách bản sao này chứa đầy đủ $n$ đầu sách nên tốn thêm bộ nhớ phụ là O(n) -->

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
|Xem kho sách |O(n) |Duyệt qua toàn bộ n đầu sách 1 lần để in thông tin và cộng dồn tổng số cuốn, tổng giá trị |
|Nhập sách |O(n) |Phải duyệt tuần tự qua tối đa $n$ đầu sách để kiểm tra xem mã sách đã tồn tại trong kho hay chưa |
|Bán sách |O(n) |Duyệt tuần tự qua tối đa $n$ đầu sách để tìm đúng mã sách cần xuất bán trước khi trừ số lượng tồn |
|Top 3 sách tồn nhiều nhất |O(nlogn) |Sử dụng hàm 'sorted()' để sắp xếp toàn bộ $n$ đầu sách theo số lượng tồn trước khi cắt lấy 3 phần tử đầu tiên |
