# Khởi tạo các biến lưu trữ trạng thái để sử dụng xuyên suốt các chức năng
shop_name_after = ""
description_after = ""
discount_list = []

while True:
    print("+=================================================================+")
    print("| HỆ THỐNG QUẢN LÝ VÀ CHUẨN HÓA THÔNG TIN SẢN PHẨM THƯƠNG MẠI ĐT  |")
    print("+=================================================================+")
    print("|  1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê               |")
    print("|  2. Chuẩn hóa tên Shop                                          |")
    print("|  3. Kiểm tra mã giảm giá hợp lệ                                 |")
    print("|  4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm           |")
    print("|  5. Thoát chương trình                                          |")
    print("+=================================================================+")
    choice = input("> Mời bạn chọn chức năng (1-5): ")

    match choice:
        case "1":
            print()
            # Bẫy 1: Tên Shop rỗng
            while True:
                shop_name = input("- Tên shop: ")
                if shop_name.strip() == "":
                    print("Tên shop không được bỏ trống. Vui lòng nhập lại!")
                else:
                    break
                    
            product_name = input("- Tên sản phẩm: ")
            
            # Bẫy 2: Mô tả rỗng
            while True:
                description = input("- Mô tả sản phẩm: ")
                if description.strip() == "":
                    print("Mô tả sản phẩm không được rỗng. Vui lòng nhập lại!")
                else:
                    break
                    
            category = input("- Danh mục sản phẩm: ")
            keywords = input("- Danh sách từ khóa tìm kiếm (cách nhau bởi dấu phẩy): ")
            
            print()
            print("- Tên shop sau khi loại bỏ khoảng trắng đầu và cuối")
            shop_name_after = shop_name.strip()
            print(shop_name_after)

            print("- Tên sản phẩm sau khi loại bỏ khoảng trắng đầu và cuối, viết hoa chữ cái đầu mỗi từ")
            product_name_after = product_name.strip().title()
            print(product_name_after)

            print("- Mô tả sản phẩm sau khi loại bỏ khoảng trắng đầu và cuối")
            description_after = description.strip()
            print(description_after)

            print("- Độ dài mô tả sản phẩm")
            description_len = len(description_after)
            print(description_len)

            print("- Danh mục sản phẩm sau khi chuẩn hóa khoảng trắng, chuyển thành chữ thường")
            category_after = category.strip().lower()
            print(category_after)

            print("- Danh sách từ khóa sau khi chuẩn hóa khoảng trắng")
            # Tách bằng dấu phẩy, sau đó dùng vòng lặp (hoặc list comprehension) để xóa khoảng trắng từng từ
            keyword_list = []
            for kw in keywords.split(","):
                if kw.strip() != "":
                    keyword_list.append(kw.strip())
            print(keyword_list)

            print("- Số lượng từ khóa tìm kiếm")
            keyword_count = len(keyword_list)
            print(keyword_count)

            print("- Mô tả sản phẩm được chuyển toàn bộ sang chữ thường")
            print(description_after.lower())

            print("- Mô tả sản phẩm được chuyển toàn bộ sang chữ hoa")
            print(description_after.upper())
            print()

        case "2":
            print()
            if shop_name_after == "":
                print("Vui lòng chạy chức năng 1 để nhập tên shop trước!")
            else:
                print("- Tên shop ban đầu")
                print(shop_name_after)
                
                print("- Tên shop sau khi được chuẩn hóa")
                # Dùng .split() không truyền tham số để tách tất cả khoảng trắng dư thừa ở giữa, sau đó nối lại bằng "-"
                shop_name_clean = "-".join(shop_name_after.lower().split())
                
                # Kiểm tra và thêm tiền tố nếu chưa có
                if shop_name_clean[:5] != "shop-":
                    shop_name_clean = "shop-" + shop_name_clean
                    
                print(shop_name_clean)
            print()

        case "3":
            print()
            discount_code = input("- Nhập mã giảm giá: ")
            
            # Cắm cờ kiểm tra từng điều kiện
            check_space = True
            if " " in discount_code:
                check_space = False
                
            check_length = True
            if len(discount_code) < 6 or len(discount_code) > 12:
                check_length = False
                
            check_upper = discount_code.isupper()
            check_alnum = discount_code.isalnum()
            
            check_prefix = True
            if discount_code[:4] != "SALE":
                check_prefix = False

            # Chuỗi if-elif-else kết luận dựa trên các cờ
            if len(discount_code) == 0:
                print("Mã giảm giá không được rỗng")
            elif check_space == False:
                print("Mã giảm giá không được chứa khoảng trắng")
            elif check_length == False:
                print("Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")
            elif check_alnum == False:
                print("Mã giảm giá chỉ được chứa chữ cái và chữ số")
            elif check_upper == False:
                print("Mã giảm giá phải được viết hoa toàn bộ")
            elif check_prefix == False:
                print("Mã giảm giá phải bắt đầu bằng chuỗi SALE")
            else:
                print("Mã giảm giá hợp lệ")
                discount_list.append(discount_code)
                print(f"-> Danh sách mã giảm giá hiện tại: {discount_list}")
            print()

        case "4":
            print()
            if description_after == "":
                print("Vui lòng chạy chức năng 1 để nhập mô tả sản phẩm trước!")
            else:
                search = input("> Từ khóa cần tìm: ")
                replace = input("> Từ khóa thay thế: ")
                
                search_count = description_after.count(search)
                
                if search_count > 0:
                    description_4 = description_after.replace(search, replace)
                    print(f"Số lần xuất hiện của từ khóa: {search_count}")
                    print("Mô tả sau khi thay thế:")
                    print(description_4)
                else:
                    print("Không tìm thấy từ khóa trong mô tả sản phẩm")
            print()

        case "5":
            print()
            print("Thoát chương trình")
            print()
            break

        case _:
            # Bẫy 3 & Bẫy 4: Bắt mọi lỗi nhập sai menu (chữ cái, số thập phân, ngoài phạm vi)
            print()
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
            print()