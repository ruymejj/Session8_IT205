shop_name = ""
product_name = ""
product_description = ""
category = ""
keywords = []
discount_codes = []


def show_menu():
    print("+========================================================+")
    print("|        HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPEE       |")
    print("+========================================================+")
    print("| 1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê       |")
    print("| 2. Chuẩn hóa tên shop                                  |")
    print("| 3. Kiểm tra mã giảm giá hợp lệ                         |")
    print("| 4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm   |")
    print("| 5. Thoát chương trình                                  |")
    print("+========================================================+")


def normalize_keywords(keyword_input):
    keyword_list = keyword_input.split(",")

    normalized_list = []
    for keyword in keyword_list:
        clean_keyword = keyword.strip()
        if clean_keyword != "":
            normalized_list.append(clean_keyword)
    return normalized_list


def show_product_report(shop_name, product_name, product_description, category, keywords):
    clean_shop_name = shop_name.strip()
    clean_product_name = product_name.strip().title()
    clean_description = product_description.strip()
    clean_category = category.strip().lower()

    description_length = len(clean_description)
    keyword_count = len(keywords)

    print("\n===== BÁO CÁO THỐNG KÊ SẢN PHẨM =====")
    print(f"Tên shop: {clean_shop_name}")
    print(f"Tên sản phẩm: {clean_product_name}")
    print(f"Mô tả sản phẩm: {clean_description}")
    print(f"Độ dài mô tả sản phẩm: {description_length}")
    print(f"Danh mục sản phẩm: {clean_category}")
    print(f"Danh sách từ khóa: {keywords}")
    print(f"Số lượng từ khóa tìm kiếm: {keyword_count}")

    print(f"Mô tả viết thường: {clean_description.lower()}")

    print(f"Mô tả viết hoa: {clean_description.upper()}")


def normalize_shop_name(shop_name):
    clean_shop_name = shop_name.strip().lower()

    clean_shop_name = "-".join(clean_shop_name.split())

    if not clean_shop_name.startswith("shop-"):
        clean_shop_name = "shop-" + clean_shop_name
    return clean_shop_name


def validate_discount_code(discount_code):
    clean_code = discount_code.strip()

    if clean_code == "":
        return False, "Mã giảm giá không được rỗng"

    if " " in clean_code:
        return False, "Mã giảm giá không được chứa khoảng trắng"

    if len(clean_code) < 6 or len(clean_code) > 12:
        return False, "Mã giảm giá phải có độ dài từ 6 đến 12 ký tự"

    if clean_code != clean_code.upper():
        return False, "Mã giảm giá phải được viết hoa toàn bộ"

    if not clean_code.isalnum():
        return False, "Mã giảm giá chỉ được chứa chữ cái và chữ số"

    if not clean_code.startswith("SALE"):
        return False, "Mã giảm giá phải bắt đầu bằng chuỗi SALE"

    return True, "Mã giảm giá hợp lệ"


def replace_keyword(product_description):
    if product_description.strip() == "":
        print("Chưa có mô tả sản phẩm để tìm kiếm và thay thế")
        return product_description

    keyword = input("Nhập từ khóa cần tìm: ").strip()
    replacement = input("Nhập từ khóa thay thế: ").strip()

    if keyword == "":
        print("Từ khóa cần tìm không được rỗng")
        return product_description

    if keyword in product_description:
        count = product_description.count(keyword)

        new_description = product_description.replace(keyword, replacement)

        print(f"Số lần xuất hiện của từ khóa: {count}")
        print(f"Mô tả sau khi thay thế: {new_description}")

        return new_description
    print("Không tìm thấy từ khóa cần tìm trong mô tả sản phẩm")
    return product_description

while True:
    show_menu()
    choice_input = input("> Mời bạn chọn chức năng (1-5): ").strip()

    if not choice_input.isdigit():
        print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5.\n")
        continue

    choice = int(choice_input)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ. Vui lòng nhập lại.\n")
        continue

    if choice == 1:
        shop_name = input("Nhập tên shop: ")

        if shop_name.strip() == "":
            print("Tên shop không được bỏ trống\n")
            continue

        product_name = input("Nhập tên sản phẩm: ")
        product_description = input("Nhập mô tả sản phẩm: ")

        if product_description.strip() == "":
            print("Mô tả sản phẩm không được rỗng\n")
            continue

        category = input("Nhập danh mục sản phẩm: ")
        keyword_input = input("Nhập danh sách từ khóa tìm kiếm, cách nhau bởi dấu phẩy: ")
        keywords = normalize_keywords(keyword_input)

        show_product_report(shop_name, product_name, product_description, category, keywords)
        print()

    elif choice == 2:
        if shop_name.strip() == "":
            print("Chưa có tên shop để chuẩn hóa. Vui lòng nhập dữ liệu ở chức năng 1 trước.\n")
            continue

        print("\n===== CHUẨN HÓA TÊN SHOP =====")
        print(f"Tên shop ban đầu: {shop_name}")
        print(f"Tên shop sau khi chuẩn hóa: {normalize_shop_name(shop_name)}\n")

    elif choice == 3:
        discount_code = input("Nhập mã giảm giá cần kiểm tra: ")

        is_valid, message = validate_discount_code(discount_code)

        if is_valid:
            clean_code = discount_code.strip()
            discount_codes.append(clean_code)

            print(message)
            print(f"Danh sách mã giảm giá hiện tại: {discount_codes}\n")
        else:
            print(message)
            print()

    elif choice == 4:
        product_description = replace_keyword(product_description)
        print()

    elif choice == 5:
        print("Thoát chương trình")
        break