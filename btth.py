def show_menu():
    print("\n========== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG ĐẠI LÝ ==========")
    print("1. Xem danh sách đơn hàng")
    print("2. Tạo mới đơn hàng đại lý")
    print("3. Cập nhật trạng thái thanh toán")
    print("4. Tính tổng doanh thu & chiết khấu")
    print("5. Thoát chương trình")
    print("======================================================")


def show_orders(orders):
    if len(orders) == 0:
        print("Danh sách đơn hàng đang trống.")
        return

    print("-" * 70)
    print(f"{'Mã đơn':<10} | {'Tên đại lý':<25} | {'Giá trị':>15} | {'Trạng thái':<10}")
    print("-" * 70)

    for order in orders:
        print(f"{order['id']:<10} | {order['name']:<25} | {order['price']:>15,} | {order['status']:<10}")

    print("-" * 70)


def add_order(orders):
    while True:
        order_id = input("Nhập mã đơn hàng: ").strip()
        if order_id != "":
            break
        print("Mã đơn hàng không được để trống.")

    for order in orders:
        if order["id"] == order_id:
            print("ERR-01: Mã đơn hàng đã tồn tại. Hủy thao tác.")
            return

    while True:
        name = input("Nhập tên đại lý: ").strip()
        if name != "":
            break
        print("Tên đại lý không được để trống.")

    while True:
        try:
            price = int(input("Nhập giá trị đơn hàng: "))
            if price > 0:
                break
            print("Giá trị đơn hàng phải lớn hơn 0.")
        except:
            print("Giá trị đơn hàng phải là số nguyên.")

    orders.append({
        "id": order_id,
        "name": name,
        "price": price,
        "status": "Unpaid"
    })

    print("Thêm đơn hàng thành công.")


def update_order_status(orders):
    order_id = input("Nhập mã đơn hàng cần cập nhật: ").strip()

    for order in orders:
        if order["id"] == order_id:
            if order["status"] == "Unpaid":
                order["status"] = "Paid"
                print("Cập nhật trạng thái thanh toán thành công.")
                return
            else:
                print("ERR-04: Đơn hàng đã thanh toán trước đó.")
                return

    print("ERR-03: Không tìm thấy mã đơn hàng.")


def calculate_revenue(orders):
    total_revenue = 0

    for order in orders:
        if order["status"] == "Paid":
            total_revenue += order["price"]

    if total_revenue >= 100000000:
        discount_percent = 5
    else:
        discount_percent = 0

    discount_money = total_revenue * discount_percent / 100

    return total_revenue, discount_percent, discount_money


def main():
    orders = [
        {"id": "HD01", "name": "Dai ly Hoang Long", "price": 45000000, "status": "Paid"},
        {"id": "HD02", "name": "Tap hoa Minh Thu", "price": 15000000, "status": "Unpaid"}
    ]

    while True:
        show_menu()

        try:
            choice = int(input("Nhập lựa chọn của bạn: "))
        except:
            print("Lựa chọn phải là số. Vui lòng nhập lại.")
            continue

        if choice == 1:
            show_orders(orders)

        elif choice == 2:
            add_order(orders)

        elif choice == 3:
            update_order_status(orders)

        elif choice == 4:
            total, percent, discount = calculate_revenue(orders)

            print("\n===== THỐNG KÊ DOANH THU =====")
            print(f"Tổng doanh thu thực tế: {total:,.0f} VND")
            print(f"Phần trăm chiết khấu: {percent}%")
            print(f"Tiền chiết khấu: {discount:,.0f} VND")

        elif choice == 5:
            print("Cảm ơn bạn đã sử dụng chương trình.")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")


main()