# 1. Phân tích và thiết kế giải pháp
# Trong hệ thống quản lý sản phẩm của cửa hàng thời trang Yody,
# dữ liệu được lưu dưới dạng list chứa nhiều dictionary. Mỗi
# dictionary đại diện cho một sản phẩm và bao gồm các thông tin 
# như mã sản phẩm, tên sản phẩm, giá bán và số lượng tồn kho. 
# Chương trình cần cho phép người dùng thực hiện các chức năng
# quản lý cơ bản như hiển thị danh sách sản phẩm, thêm sản phẩm
# mới, cập nhật sản phẩm, xóa sản phẩm và thoát chương trình.

# Dữ liệu đầu vào của chương trình bao gồm:

# * Lựa chọn menu của người dùng.
# * Mã sản phẩm.
# * Tên sản phẩm.
# * Giá sản phẩm.
# * Số lượng sản phẩm.

# Trong đó:

# * Mã sản phẩm và tên sản phẩm có kiểu dữ liệu string.
# * Giá sản phẩm và số lượng sản phẩm có kiểu dữ liệu integer.
# * Danh sách sản phẩm được lưu bằng kiểu list.
# * Mỗi sản phẩm được lưu bằng kiểu dictionary.

# Dữ liệu đầu ra là danh sách sản phẩm sau khi xử lý hoặc các thông báo như:

# * “Thêm sản phẩm thành công”
# * “Mã sản phẩm bị trùng”
# * “Không tìm thấy mã sản phẩm cần cập nhật!”
# * “Không tìm thấy mã sản phẩm cần xoá!”
# * “Giá/Số lượng không hợp lệ”
# * “Lựa chọn không hợp lệ, vui lòng nhập lại!”

# Chương trình sử dụng:

# * Vòng lặp while để hiển thị menu liên tục.
# * Câu lệnh if...elif...else để xử lý menu.
# * Vòng lặp for để duyệt danh sách sản phẩm.
# * Hàm strip() để xóa khoảng trắng dư thừa.
# * Hàm upper() để chuẩn hóa mã sản phẩm thành chữ hoa.
# * append() để thêm sản phẩm mới vào list.
# * remove() để xóa sản phẩm khỏi list.
# * try-except để kiểm tra dữ liệu số hợp lệ.

# Thuật toán chương trình:

# Bước 1: Khởi tạo danh sách sản phẩm ban đầu.

# Bước 2: Hiển thị menu chức năng.

# Bước 3: Người dùng nhập lựa chọn menu.

# Bước 4:

# * Nếu chọn 1 → Hiển thị danh sách sản phẩm.
# * Nếu chọn 2 → Thêm sản phẩm mới.
# * Nếu chọn 3 → Cập nhật thông tin sản phẩm.
# * Nếu chọn 4 → Xóa sản phẩm.
# * Nếu chọn 5 → Thoát chương trình.
# * Nếu nhập sai → Hiển thị thông báo lỗi.

# Bước 5: Quay lại menu cho đến khi người dùng chọn thoát.

# 2. Code hoàn chỉnh

# Danh sách sản phẩm ban đầu

product_list = [
{
"product_id": "SP001",
"product_name": "Áo polo nam",
"price": 299000,
"quantity": 20
},
{
"product_id": "SP002",
"product_name": "Quần kaki nam",
"price": 399000,
"quantity": 15
},
{
"product_id": "SP003",
"product_name": "Váy công sở nữ",
"price": 459000,
"quantity": 10
}
]

while True:


    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ")

    # Chức năng hiển thị sản phẩm
    if choice == "1":

        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")

        else:
            print("Danh sách sản phẩm hiện tại:")

            for index, product in enumerate(product_list, start=1):

                print(
                    f"{index}. Mã SP: {product['product_id']} | "
                    f"Tên: {product['product_name']} | "
                    f"Giá: {product['price']} | "
                    f"Số lượng: {product['quantity']}"
                )

    # Chức năng thêm sản phẩm
    elif choice == "2":

        product_id = input(
            "Nhập mã sản phẩm: "
        ).strip().upper()

        # Kiểm tra mã sản phẩm trùng
        is_duplicate = False

        for product in product_list:

            if product["product_id"] == product_id:
                is_duplicate = True
                break

        if is_duplicate:
            print("Mã sản phẩm bị trùng")

        else:
            product_name = input(
                "Nhập tên sản phẩm: "
            )

            # Kiểm tra giá sản phẩm
            try:
                price = int(
                    input("Nhập giá sản phẩm: ")
                )

                if price <= 0:
                    print("Giá/Số lượng không hợp lệ")
                    continue

            except:
                print("Giá/Số lượng không hợp lệ")
                continue

            # Kiểm tra số lượng
            try:
                quantity = int(
                    input("Nhập số lượng sản phẩm: ")
                )

                if quantity <= 0:
                    print("Giá/Số lượng không hợp lệ")
                    continue

            except:
                print("Giá/Số lượng không hợp lệ")
                continue

            # Tạo sản phẩm mới
            new_product = {
                "product_id": product_id,
                "product_name": product_name,
                "price": price,
                "quantity": quantity
            }

            # Thêm vào danh sách
            product_list.append(new_product)

            print("Thêm sản phẩm thành công")

    # Chức năng cập nhật sản phẩm
    elif choice == "3":

        product_id = input(
            "Nhập mã sản phẩm cần cập nhật: "
        ).strip().upper()

        found = False

        for product in product_list:

            if product["product_id"] == product_id:

                found = True

                new_name = input(
                    "Nhập tên sản phẩm mới: "
                )

                # Kiểm tra giá mới
                try:
                    new_price = int(
                        input("Nhập giá sản phẩm mới: ")
                    )

                    if new_price <= 0:
                        print("Giá/Số lượng không hợp lệ")
                        break

                except:
                    print("Giá/Số lượng không hợp lệ")
                    break

                # Kiểm tra số lượng mới
                try:
                    new_quantity = int(
                        input("Nhập số lượng mới: ")
                    )

                    if new_quantity <= 0:
                        print("Giá/Số lượng không hợp lệ")
                        break

                except:
                    print("Giá/Số lượng không hợp lệ")
                    break

                # Cập nhật thông tin
                product["product_name"] = new_name
                product["price"] = new_price
                product["quantity"] = new_quantity

                print("Cập nhật sản phẩm thành công")

                break

        if found == False:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")

    # Chức năng xóa sản phẩm
    elif choice == "4":

        product_id = input(
            "Nhập mã sản phẩm cần xóa: "
        ).strip().upper()

        found = False

        for product in product_list:

            if product["product_id"] == product_id:

                found = True

                product_list.remove(product)

                print("Xóa sản phẩm thành công")

                break

        if found == False:
            print("Không tìm thấy mã sản phẩm cần xoá!")

    # Thoát chương trình
    elif choice == "5":

        print("Thoát chương trình.")
        break

    # Trường hợp nhập sai menu
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
