sender_name = ""
sender_phone = ""
pickup_address = ""
receiver_name = ""
receiver_phone = ""
delivery_address = ""
delivery_note = ""

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Nhập dữ liệu đơn hàng và xem báo cáo")
    print("2. Chuẩn hóa mã đơn hàng")
    print("3. Ẩn số điện thoại khách hàng")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    match choice:
        case "1":

            sender_name = input("Tên người gửi: ")
            if sender_name.strip() == "":
                print("Tên người gửi không được bỏ trống")
                continue

            sender_phone = input("SĐT người gửi: ")
            if sender_phone.strip() == "":
                print("SĐT người gửi không được bỏ trống")
                continue

            pickup_address = input("Địa chỉ lấy hàng: ")
            if pickup_address.strip() == "":
                print("Địa chỉ lấy hàng không được bỏ trống")
                continue

            receiver_name = input("Tên người nhận: ")
            if receiver_name.strip() == "":
                print("Tên người nhận không được bỏ trống")
                continue

            receiver_phone = input("SĐT người nhận: ")
            if receiver_phone.strip() == "":
                print("SĐT người nhận không được bỏ trống")
                continue

            delivery_address = input("Địa chỉ giao hàng: ")
            if delivery_address.strip() == "":
                print("Địa chỉ giao hàng không được bỏ trống")
                continue

            delivery_note = input("Ghi chú giao hàng: ")
            if delivery_note.strip() == "":
                print("Ghi chú giao hàng không được bỏ trống")
                continue

            sender_name = sender_name.strip().title()
            receiver_name = receiver_name.strip().title()

            pickup_address = " ".join(
                pickup_address.strip().split()
            )

            delivery_address = " ".join(
                delivery_address.strip().split()
            )

            delivery_note = delivery_note.strip()

            print("\n===== BÁO CÁO ĐƠN HÀNG =====")

            print("Người gửi:", sender_name)
            print("Người nhận:", receiver_name)

            print("Địa chỉ lấy hàng:", pickup_address)
            print("Địa chỉ giao hàng:", delivery_address)

            print("Ghi chú:", delivery_note)

            print("Độ dài ghi chú:",
                  len(delivery_note))

            print("Số từ trong ghi chú:",
                  len(delivery_note.split()))

            print("Ghi chú chữ thường:",
                  delivery_note.lower())

            print("Ghi chú chữ hoa:",
                  delivery_note.upper())
        case "2":
            order_code = input("Nhập mã đơn hàng: ")
            if order_code.strip() == "":
                print("Mã đơn hàng không được bỏ trống")
                continue
            original_code = order_code
            order_code = order_code.strip()
            order_code = order_code.upper()
            order_code = "-".join(order_code.split())

            if not order_code.startswith("GRAB-"):
                order_code = "GRAB-" + order_code
            print("Mã ban đầu:", original_code)
            print("Mã chuẩn hóa:", order_code)
        case "3":

            if sender_phone == "" or receiver_phone == "":
                print("Chưa có dữ liệu số điện thoại")
                continue
            if not sender_phone.isdigit():
                print("Số điện thoại người gửi không hợp lệ")
                continue
            if len(sender_phone) != 10:
                print("Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")
                continue
            if not receiver_phone.isdigit():
                print("Số điện thoại người nhận không hợp lệ")
                continue
            if len(receiver_phone) != 10:
                print("Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")
                continue
            hidden_sender = (sender_phone[:3] + "*****" + sender_phone[-2:])

            hidden_receiver = (receiver_phone[:3] + "*****" + receiver_phone[-2:])

            print("SĐT người gửi:", hidden_sender)

            print("SĐT người nhận:", hidden_receiver)
        case "4":
            if delivery_note.strip() == "":
                print("Chưa có ghi chú giao hàng để tìm kiếm")
                continue
            find_word = input("Nhập từ khóa cần tìm: ")
            replace_word = input("Nhập từ khóa thay thế: ")
            count_word = delivery_note.count(find_word)

            if count_word == 0:
                print("Không tìm thấy từ khóa trong ghi chú")
            else:
                new_note = delivery_note.replace(find_word, replace_word)
                print(f"Số lần xuất hiện của từ khóa: {count_word}")
                print("Ghi chú sau khi thay thế:")
                print(new_note)
        case "5":
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập từ 1 đến 5")