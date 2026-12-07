"""Chương trình menu dòng lệnh quản lý kho sách Fahasa. Chạy: python main.py"""
from kho_sach import (
    make_books,
    money,
    format_book,
    stock_summary,
    find_book,
    add_stock,
    add_book,
    sell_book,
    top_stock,
)


def show_menu():
    """In menu chính."""
    print()
    print("===== FAHASA NGUYỄN HUỆ - QUẢN LÝ KHO SÁCH =====")
    print("1. Xem kho sách")
    print("2. Nhập sách")
    print("3. Bán sách")
    print("4. Top 3 sách tồn nhiều nhất")
    print("5. Thoát")


def show_books_menu(books):
    """Chức năng 1: xem danh sách đầu sách và dòng tổng kết kho."""
    if len(books) == 0:
        print("Kho sách đang trống.")
        print("Tổng: 0 đầu sách, 0 cuốn, trị giá 0đ")
        return

    for idx, book in enumerate(books, start=1):
        print(f"{idx}. {format_book(book)}")

    total_titles, total_copies, total_value = stock_summary(books)
    print(f"Tổng: {total_titles} đầu sách, {total_copies} cuốn, trị giá {money(total_value)}")


def import_book_menu(books):
    """Chức năng 2: nhập thêm sách cho mã đã có hoặc thêm đầu sách mới."""
    raw_code = input("Mã sách: ")
    clean_code = raw_code.strip().upper()

    if clean_code == "":
        print("Lỗi: Mã sách không được để trống")
        return

    existing_book = find_book(books, clean_code)
    if existing_book is not None:
        print(f"Mã đã có: {existing_book[1]} (tồn {existing_book[2]}).")
        qty_text = input("Số lượng nhập thêm: ")
        try:
            new_stock = add_stock(existing_book, qty_text)
            print(f"Đã cộng thêm sách. Tồn mới: {new_stock}.")
        except ValueError as err:
            print(f"Lỗi: {err}")
    else:
        title = input("Tên sách: ")
        price_text = input("Giá bán (đồng): ")
        qty_text = input("Số lượng nhập: ")
        try:
            new_book = add_book(books, clean_code, title, price_text, qty_text)
            print(f"Đã thêm sách mới {new_book[0]}. Kho có {len(books)} đầu sách.")
        except ValueError as err:
            print(f"Lỗi: {err}")


def sell_book_menu(books):
    """Chức năng 3: bán sách theo mã và số lượng."""
    code = input("Mã sách: ")
    qty_text = input("Số lượng bán: ")
    try:
        updated_book = sell_book(books, code, qty_text)
        print(f"Đã bán. {updated_book[1]} còn {updated_book[2]} cuốn.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def top_stock_menu(books):
    """Chức năng 4: hiển thị top 3 đầu sách tồn nhiều nhất."""
    print("Top 3 sách tồn nhiều nhất:")
    top_list = top_stock(books, 3)
    for idx, book in enumerate(top_list, start=1):
        print(f"{idx}. {format_book(book)}")


def main():
    """Vòng lặp menu chính của chương trình."""
    books = make_books()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_books_menu(books)
        elif choice == "2":
            import_book_menu(books)
        elif choice == "3":
            sell_book_menu(books)
        elif choice == "4":
            top_stock_menu(books)
        elif choice == "5":
            print("Đã đóng sổ kho. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()