product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]


# Tìm sản phẩm theo mã
def find_product_by_id(product_id):
    for product in product_list:
        if product["product_id"] == product_id:
            return product
    return None


# Kiểm tra số nguyên dương
def is_positive_integer(value):
    try:
        value = int(value)
        return value > 0
    except ValueError:
        return False


# Xác định trạng thái tồn kho
def get_stock_status(quantity):
    if quantity == 0:
        return "Hết hàng"
    elif quantity <= 5:
        return "Sắp hết hàng"
    return "Còn hàng"


# Hiển thị danh sách sản phẩm
def display_products():
    if not product_list:
        print("Danh sách sản phẩm hiện đang trống.")
        return

    print("Danh sách sản phẩm hiện tại:")

    for index, product in enumerate(product_list, start=1):
        status = get_stock_status(product["quantity"])

        print(
            f"{index}. Mã SP: {product['product_id']} | "
            f"Tên: {product['product_name']} | "
            f"Giá: {product['price']} | "
            f"Tồn kho: {product['quantity']} | "
            f"Đã bán: {product['sold']} | "
            f"Trạng thái: {status}"
        )


# Bán sản phẩm
def sell_product():
    product_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()

    product = find_product_by_id(product_id)

    if not product:
        print("Không tìm thấy sản phẩm cần bán")
        return

    quantity = input("Nhập số lượng khách mua: ").strip()

    if not is_positive_integer(quantity):
        print("Số lượng mua không hợp lệ")
        return

    quantity = int(quantity)

    if quantity > product["quantity"]:
        print("Số lượng trong kho không đủ để bán")
        return

    product["quantity"] -= quantity
    product["sold"] += quantity

    total_amount = quantity * product["price"]

    print(f"Khách cần thanh toán: {total_amount}")


# Nhập thêm hàng
def import_stock():
    product_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()

    product = find_product_by_id(product_id)

    if not product:
        print("Không tìm thấy sản phẩm cần nhập kho")
        return

    quantity = input("Nhập số lượng nhập thêm: ").strip()

    if not is_positive_integer(quantity):
        print("Số lượng nhập kho không hợp lệ")
        return

    quantity = int(quantity)

    product["quantity"] += quantity

    print("Nhập kho thành công")


# Báo cáo doanh thu
def revenue_report():
    total_revenue = 0
    best_seller = None
    max_sold = 0

    has_sales = False

    print("===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")

    for index, product in enumerate(product_list, start=1):
        revenue = product["price"] * product["sold"]

        if product["sold"] > 0:
            has_sales = True

        total_revenue += revenue

        print(
            f"{index}. {product['product_name']} | "
            f"Đã bán: {product['sold']} | "
            f"Doanh thu: {revenue}"
        )

        if product["sold"] > max_sold:
            max_sold = product["sold"]
            best_seller = product["product_name"]

    if not has_sales:
        print("Chưa có doanh thu phát sinh.")
        return

    print(f"\nTổng doanh thu: {total_revenue}")
    print(f"Sản phẩm bán chạy nhất: {best_seller}")


# Chương trình chính
while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ").strip()

    if choice == "1":
        display_products()

    elif choice == "2":
        sell_product()

    elif choice == "3":
        import_stock()

    elif choice == "4":
        revenue_report()

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")


"""
Phân tích Input/Output:

Input:
- choice: str
- product_id: str
- quantity: str

Output:
- Danh sách sản phẩm và trạng thái tồn kho
- Thông báo bán hàng thành công hoặc lỗi
- Thông báo nhập kho thành công hoặc lỗi
- Báo cáo doanh thu
- Thông báo thoát chương trình

Đề xuất giải pháp:

- Sử dụng list chứa dictionary để quản lý sản phẩm
- Chuẩn hóa mã sản phẩm bằng strip() và upper()
- Tạo hàm tìm sản phẩm theo product_id
- Kiểm tra số nguyên dương bằng try-except
- Khi bán hàng:
    + Kiểm tra tồn kho
    + Giảm quantity
    + Tăng sold
    + Tính tiền thanh toán
- Khi nhập kho:
    + Tăng quantity
- Khi báo cáo:
    + Tính doanh thu từng sản phẩm
    + Tính tổng doanh thu
    + Tìm sản phẩm bán chạy nhất

Thuật toán:

Bước 1:
- Khởi tạo danh sách sản phẩm

Bước 2:
- Hiển thị menu

Bước 3:
- Nhận lựa chọn người dùng

Nếu chọn 1:
- Duyệt danh sách sản phẩm
- Xác định trạng thái tồn kho
- Hiển thị dữ liệu

Nếu chọn 2:
- Nhập mã sản phẩm
- Chuẩn hóa mã
- Tìm sản phẩm
- Kiểm tra số lượng mua
- Kiểm tra tồn kho
- Cập nhật quantity và sold
- Tính tiền thanh toán

Nếu chọn 3:
- Nhập mã sản phẩm
- Chuẩn hóa mã
- Tìm sản phẩm
- Kiểm tra số lượng nhập
- Cộng thêm vào tồn kho

Nếu chọn 4:
- Duyệt danh sách sản phẩm
- Tính doanh thu từng sản phẩm
- Tính tổng doanh thu
- Tìm sản phẩm bán chạy nhất
- Hiển thị báo cáo

Nếu chọn 5:
- Thoát chương trình

Ngược lại:
- Thông báo lựa chọn không hợp lệ

Lặp lại menu cho đến khi người dùng chọn 5
"""