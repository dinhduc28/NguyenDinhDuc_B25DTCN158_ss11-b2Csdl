from mau_in import (
    make_templates,
    add_template,
    check_template_detail,
    clean
)


def show_menu():
    print("\n===== SAPO - MẪU IN HÓA ĐƠN =====")
    print("1. Xem các mẫu in")
    print("2. Thêm mẫu in")
    print("3. Kiểm tra một mẫu")
    print("4. Thoát")


def show_templates(templates):
    if len(templates) == 0:
        print("Chưa có mẫu in")
        return

    for index, template in enumerate(templates, start=1):
        print(f"{index}. {template}")


def check_menu():
    print("1. Chỉ báo đúng/sai  2. Chi tiết lỗi")


def main():
    # Khởi tạo danh sách mẫu in
    templates = make_templates()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-4): ").strip()

        # Chức năng 1: Xem mẫu in
        if choice == "1":
            show_templates(templates)

        # Chức năng 2: Thêm mẫu in
        elif choice == "2":
            template = input("Mẫu in: ")

            is_added, message = add_template(
                templates, template
            )

            print(message)

        # Chức năng 3: Kiểm tra mẫu in
        elif choice == "3":
            check_menu()

            sub_choice = input(
                "Chọn cách kiểm tra: "
            ).strip()

            # Kiểm tra lựa chọn menu phụ
            if sub_choice not in ("1", "2"):
                print(
                    "Lỗi: Vui lòng chọn cách kiểm tra 1 hoặc 2"
                )
                continue

            template = input("Mẫu in: ")
            template = clean(template)

            is_valid, message = check_template_detail(template)

            # Chế độ chỉ báo đúng/sai
            if sub_choice == "1":
                if is_valid:
                    print("Hợp lệ")
                else:
                    print("Không hợp lệ")

            # Chế độ hiển thị lỗi chi tiết
            elif sub_choice == "2":
                if is_valid:
                    print("Hợp lệ")
                else:
                    print(message)

        # Chức năng 4: Thoát
        elif choice == "4":
            print("Đã thoát chương trình.")
            break

        # Lựa chọn menu không hợp lệ
        else:
            print(
                "Lỗi: Vui lòng chọn chức năng từ 1 đến 4"
            )


if __name__ == "__main__":
    main()