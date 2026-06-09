available_seats = 50
flight_revenue = 0.0
BASE_PRICE = 2000.0
MAX_SEATS = 50


def calculate_ticket_cost(quantity, ticket_class):
   
    if ticket_class == 1:
        unit_price = BASE_PRICE
    else:
        unit_price = BASE_PRICE * 1.5

    subtotal = quantity * unit_price
    service_fee = subtotal * 0.05

    return subtotal + service_fee


def book_ticket(quantity, total_cost):
    global available_seats, flight_revenue

    if quantity > available_seats:
        print(f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống.")
        return False

    available_seats -= quantity
    flight_revenue += total_cost

    print(f"Đặt vé thành công! Ghế trống còn lại: {available_seats}")
    return True


def refund_ticket(quantity):
    global available_seats, flight_revenue

    if available_seats + quantity > MAX_SEATS:
        print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
        return None

    refund_amount = quantity * BASE_PRICE * 0.8

    available_seats += quantity
    flight_revenue -= refund_amount

    return refund_amount


def display_flight_status():
  
    booked_seats = MAX_SEATS - available_seats

    print("\n--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: {MAX_SEATS}")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue}")


while True:
    print("\n============= SKYBOOKING SYSTEM =============")
    print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
    print("1. Đặt vé máy bay")
    print("2. Hủy vé & Hoàn tiền")
    print("3. Xem tình trạng chuyến bay")
    print("4. Đóng hệ thống")
    print("=============================================")

    choice = input("Chọn chức năng (1-4): ")

    if choice == "1":
        print("\n--- ĐẶT VÉ MÁY BAY ---")

        quantity = int(input("Nhập số lượng vé: "))

        if quantity <= 0:
            print("Lỗi: Số lượng vé phải lớn hơn 0.")
            continue

        ticket_class = int(input("Chọn hạng vé (1: Economy, 2: Business): "))

        if ticket_class not in [1, 2]:
            print("Lỗi: Hạng vé không hợp lệ.")
            continue

        total_cost = calculate_ticket_cost(quantity, ticket_class)

        if ticket_class == 1:
            class_name = "Economy"
            unit_price = BASE_PRICE
        else:
            class_name = "Business"
            unit_price = BASE_PRICE * 1.5

        subtotal = quantity * unit_price
        service_fee = subtotal * 0.05

        print("-> Xác nhận đặt chỗ:")
        print(f"Số lượng: {quantity} | Hạng: {class_name}")
        print(f"Tạm tính: ${subtotal}")
        print(f"Phí dịch vụ (5%): ${service_fee}")
        print(f"Tổng thanh toán: ${total_cost}")

        book_ticket(quantity, total_cost)

    elif choice == "2":
        print("\n--- HỦY VÉ & HOÀN TIỀN ---")

        quantity = int(input("Nhập số lượng vé muốn hủy: "))

        if quantity <= 0:
            print("Lỗi: Số lượng vé phải lớn hơn 0.")
            continue

        refund_amount = refund_ticket(quantity)

        if refund_amount is not None:
            print(f"Hủy vé thành công. Hệ thống đã hoàn lại: ${refund_amount}")
            print(f"Ghế trống hiện tại: {available_seats}")

    elif choice == "3":
        display_flight_status()

    elif choice == "4":
        print("Đóng hệ thống. Cảm ơn đã sử dụng SkyBooking!")
        break

    else:
        print("Vui lòng chọn từ 1 đến 4.")