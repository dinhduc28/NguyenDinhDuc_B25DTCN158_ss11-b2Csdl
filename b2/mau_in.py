class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedStack:
    def __init__(self):
        self.top = None
        self.count = 0

    def push(self, value):
        new_node = Node(value)
        new_node.next = self.top
        self.top = new_node
        self.count += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")

        value = self.top.data
        self.top = self.top.next
        self.count -= 1
        return value

    def peek(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self.top.data

    def is_empty(self):
        return self.top is None

    def size(self):
        return self.count


def clean(value):
    return value.strip()


def make_templates():
    return [
        "Khách: {ten_khach} - Đơn [ma_don]",
        "Tổng tiền: (tong_tien) đồng",
        'Ghi chú: "(không xuất hóa đơn đỏ" {ghi_chu}'
    ]


def check_template(template):
    """
    Kiểm tra mẫu in bằng LinkedStack.

    Trả về:
    (True, "") nếu hợp lệ.
    (False, thông báo lỗi) nếu không hợp lệ.

    Các lỗi:
    - Mẫu rỗng hoặc dài hơn 200 ký tự.
    - Ngoặc đóng không có ngoặc mở.
    - Ngoặc đóng không khớp với ngoặc mở.
    - Nháy kép chưa đóng.
    - Ngoặc mở chưa đóng.
    """

    template = clean(template)

    # Kiểm tra dữ liệu đầu vào
    if len(template) == 0:
        return False, "Lỗi: Mẫu in không được để trống"

    if len(template) > 200:
        return False, "Lỗi: Mẫu in không được dài quá 200 ký tự"

    stack = LinkedStack()

    opening_brackets = "([{"
    closing_brackets = ")]}"

    matching = {
        ")": "(",
        "]": "[",
        "}": "{"
    }

    in_quote = False
    quote_position = 0

    # Duyệt từng ký tự và đếm vị trí từ 1
    for index, char in enumerate(template, start=1):

        # Xử lý dấu nháy kép
        if char == '"':
            if not in_quote:
                in_quote = True
                quote_position = index
            else:
                in_quote = False

            continue

        # Bỏ qua nội dung trong nháy kép
        if in_quote:
            continue

        # Gặp ngoặc mở thì đưa vào Stack
        if char in opening_brackets:
            stack.push((char, index))

        # Gặp ngoặc đóng thì kiểm tra
        elif char in closing_brackets:

            if stack.is_empty():
                return False, (
                    f"Vị trí {index}: dấu '{char}' "
                    "không có dấu mở tương ứng"
                )

            opening_char, opening_position = stack.peek()

            if opening_char != matching[char]:
                return False, (
                    f"Vị trí {index}: dấu '{char}' không khớp "
                    f"với '{opening_char}' ở vị trí {opening_position}"
                )

            stack.pop()

    # Kiểm tra nháy kép chưa đóng
    if in_quote:
        return False, (
            f"Vị trí {quote_position}: dấu '\"' chưa được đóng"
        )

    # Kiểm tra ngoặc mở chưa đóng
    if not stack.is_empty():
        opening_char, opening_position = stack.peek()

        return False, (
            f"Vị trí {opening_position}: dấu '{opening_char}' "
            "chưa được đóng"
        )

    return True, ""


def is_balanced(template):
    """
    Kiểm tra mẫu có hợp lệ hay không.
    Trả về True hoặc False.
    """
    is_valid, _ = check_template(template)
    return is_valid


def add_template(templates, template):
    # Làm sạch dữ liệu
    template = clean(template)

    # Kiểm tra mẫu in
    is_valid, error_message = check_template(template)

    if not is_valid:
        return False, error_message

    # Chỉ thêm mẫu khi hợp lệ
    templates.append(template)

    return True, "Đã thêm mẫu in"


def check_template_detail(template):
    # Trả về kết quả và thông báo lỗi chi tiết
    return check_template(template)