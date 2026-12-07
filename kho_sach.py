"""Nghiệp vụ quản lý kho sách của nhà sách Fahasa chi nhánh Nguyễn Huệ.

Mỗi đầu sách là một list: [mã sách, tên sách, số cuốn tồn, giá bán (đồng)].
"""

SAMPLE_BOOKS = [
    ["FB001", "Đắc Nhân Tâm", 12, 86000],
    ["FB002", "Nhà Giả Kim", 25, 79000],
    ["FB003", "Tuổi Trẻ Đáng Giá Bao Nhiêu", 8, 90000],
    ["FB004", "Cây Cam Ngọt Của Tôi", 25, 108000],
    ["FB005", "Mắt Biếc", 4, 110000],
]


def make_books():
    """Có sẵn. Trả về bản sao danh sách sách mẫu (sửa bản sao không làm đổi SAMPLE_BOOKS)."""
    return [book[:] for book in SAMPLE_BOOKS]


def money(amount):
    """Có sẵn. 135000 -> "135.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def format_book(book):
    """Có sẵn. Một dòng mô tả đầu sách: "FB001 | Đắc Nhân Tâm | tồn 12 | 86.000đ"."""
    return f"{book[0]} | {book[1]} | tồn {book[2]} | {money(book[3])}"


def _parse_positive_int(text, error_message):
    """Hàm phụ trợ kiểm tra chuỗi số nguyên dương (> 0), sai thì báo ValueError."""
    clean_text = str(text).strip()
    if not clean_text.isdigit():
        raise ValueError(error_message)
    value = int(clean_text)
    if value <= 0:
        raise ValueError(error_message)
    return value


def stock_summary(books):
    """Trả về bộ (số đầu sách, tổng số cuốn tồn, tổng giá trị tồn kho)."""
    total_titles = len(books)
    total_copies = 0
    total_value = 0

    for book in books:
        total_copies += book[2]
        total_value += book[2] * book[3]

    return total_titles, total_copies, total_value


def find_book(books, code):
    """Tìm đầu sách theo mã (không phân biệt hoa thường, bỏ khoảng trắng hai đầu).
    Trả về list đầu sách tìm thấy hoặc None nếu không có."""
    target_code = code.strip().upper()
    for book in books:
        if book[0].strip().upper() == target_code:
            return book
    return None


def add_stock(book, qty_text):
    """Nhập thêm sách cho đầu sách đã có trong kho.
    Cộng dồn tồn và trả về số tồn mới. Số lượng sai báo ValueError."""
    qty = _parse_positive_int(qty_text, "Số lượng phải là số nguyên dương")
    book[2] += qty
    return book[2]


def add_book(books, code, title, price_text, qty_text):
    """Thêm đầu sách mới vào cuối kho và trả về đầu sách mới.
    Dữ liệu sai báo ValueError và giữ nguyên danh sách kho."""
    clean_code = code.strip().upper()
    if clean_code == "":
        raise ValueError("Mã sách không được để trống")

    if find_book(books, clean_code) is not None:
        raise ValueError(f"Mã sách {clean_code} đã có trong kho")

    clean_title = title.strip()
    if clean_title == "":
        raise ValueError("Tên sách không được để trống")

    price = _parse_positive_int(price_text, "Giá bán phải là số nguyên dương")
    qty = _parse_positive_int(qty_text, "Số lượng phải là số nguyên dương")

    new_book = [clean_code, clean_title, qty, price]
    books.append(new_book)
    return new_book


def sell_book(books, code, qty_text):
    """Bán sách theo mã và số lượng. Trừ tồn và trả về đầu sách sau khi cập nhật.
    Mã không có, số lượng sai hoặc bán quá tồn đều báo ValueError."""
    clean_code = code.strip().upper()
    book = find_book(books, clean_code)
    if book is None:
        raise ValueError(f"Mã sách {clean_code} không có trong kho")

    qty = _parse_positive_int(qty_text, "Số lượng phải là số nguyên dương")
    if qty > book[2]:
        raise ValueError(f"Không đủ sách: còn {book[2]} cuốn")

    book[2] -= qty
    return book


def top_stock(books, k=3):
    """Trả về danh sách tối đa k đầu sách tồn nhiều nhất (tồn bằng nhau giữ thứ tự trong kho).
    Không làm thay đổi thứ tự danh sách books gốc."""
    ranked_books = sorted(books, key=lambda book: book[2], reverse=True)
    return ranked_books[:k]