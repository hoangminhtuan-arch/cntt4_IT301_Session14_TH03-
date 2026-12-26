
"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang."""


def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (
        ("0912345678", "PARA x2, VITC x1"),
        ("0987654321", "AMOX x1"),
        ("0912345678", "VITC x3")
    ):
        add_order(book, phone, items)
    return book


def parse_items(text):
    """Kiểm tra và tách danh sách thuốc."""
    import re

    result = []
    seen = set()

    # Tách các dòng thuốc bằng dấu phẩy
    parts = text.split(",")

    for part in parts:
        part = part.strip()

        # Kiểm tra định dạng MÃ x SỐ LƯỢNG
        match = re.fullmatch(
            r"([A-Za-z0-9]{2,8})\s+x\s*(\d+)",
            part,
            re.IGNORECASE
        )

        if not match:
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        medicine = match.group(1).upper()
        quantity = int(match.group(2))

        # Kiểm tra số lượng
        if quantity < 1 or quantity > 10:
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        # Kiểm tra thuốc trùng
        if medicine in seen:
            raise ValueError(f"Thuốc lặp trong đơn: {medicine}")

        seen.add(medicine)
        result.append((medicine, quantity))

    return result


def add_order(book, phone_text, items_text):
    """Tạo đơn mới; trả mã đơn DTxxxx."""
    import re

    # Chuẩn hóa số điện thoại
    phone = "".join(phone_text.split())

    if not re.fullmatch(r"0\d{9}", phone):
        raise ValueError(
            "Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0"
        )

    # Phải kiểm tra thuốc trước khi cấp mã đơn
    items = parse_items(items_text)

    order_code = f"DT{book['next']:04d}"

    # Lưu thông tin đơn
    book["orders"][order_code] = {
        "phone": phone,
        "items": items
    }

    # Gom mã đơn theo số điện thoại
    book["by_phone"].setdefault(phone, []).append(order_code)

    # Chỉ tăng mã khi tạo đơn thành công
    book["next"] += 1

    return order_code


def orders_of(book, phone_text):
    """Trả danh sách mã đơn của khách theo thứ tự tạo."""
    import re

    phone = "".join(phone_text.split())

    if not re.fullmatch(r"0\d{9}", phone):
        raise ValueError(
            "Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0"
        )

    if phone not in book["by_phone"] or not book["by_phone"][phone]:
        raise ValueError(f"Khách {phone} chưa có đơn")

    return book["by_phone"][phone].copy()


def top_medicine(book, phone_text):
    """Tìm thuốc khách mua nhiều nhất."""
    order_codes = orders_of(book, phone_text)

    totals = {}
    order_sequence = []

    # Cộng số lượng thuốc qua tất cả đơn
    for code in order_codes:
        order = book["orders"][code]

        for medicine, quantity in order["items"]:
            if medicine not in totals:
                totals[medicine] = 0
                order_sequence.append(medicine)

            totals[medicine] += quantity

    # Tìm thuốc có tổng số lượng lớn nhất
    best_medicine = order_sequence[0]

    for medicine in order_sequence:
        if totals[medicine] > totals[best_medicine]:
            best_medicine = medicine

    return best_medicine, totals[best_medicine]


def cancel_order(book, order_text):
    """Hủy đơn; trả về số điện thoại của đơn."""
    order_code = order_text.strip().upper()

    if order_code not in book["orders"]:
        raise ValueError(f"Không có đơn {order_code}")

    # Lấy số điện thoại trước khi xóa
    phone = book["orders"][order_code]["phone"]

    # Xóa đơn khỏi danh sách chính
    del book["orders"][order_code]

    # Xóa mã đơn khỏi danh sách của khách
    book["by_phone"][phone].remove(order_code)

    return phone
