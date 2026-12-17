
"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang."""

import re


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


def _normalize_phone(phone_text):
    """Bỏ khoảng trắng và kiểm tra số điện thoại."""
    phone = "".join(str(phone_text).split())

    if not re.fullmatch(r"0\d{9}", phone):
        raise ValueError(
            "Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0"
        )

    return phone


def parse_items(text):
    """Chuyển chuỗi thuốc thành list (mã thuốc, số lượng)."""
    result = []
    seen = set()

    for part in str(text).split(","):
        line = part.strip()

        match = re.fullmatch(
            r"([A-Za-z0-9]{2,8})\s+[xX]\s*(\d+)",
            line
        )

        if not match:
            raise ValueError(f"Dòng thuốc sai dạng: {line}")

        code = match.group(1).upper()
        quantity = int(match.group(2))

        if quantity < 1 or quantity > 10:
            raise ValueError(f"Dòng thuốc sai dạng: {line}")

        if code in seen:
            raise ValueError(f"Thuốc lặp trong đơn: {code}")

        seen.add(code)
        result.append((code, quantity))

    return result


def add_order(book, phone_text, items_text):
    """Tạo đơn mới và trả về mã đơn."""
    phone = _normalize_phone(phone_text)
    items = parse_items(items_text)

    order_code = f"DT{book['next']:04d}"

    book["orders"][order_code] = {
        "phone": phone,
        "items": items
    }

    book["by_phone"].setdefault(phone, []).append(order_code)

    book["next"] += 1

    return order_code


def orders_of(book, phone_text):
    """Trả về danh sách mã đơn của khách theo thứ tự tạo."""
    phone = _normalize_phone(phone_text)

    order_codes = book["by_phone"].get(phone, [])

    if not order_codes:
        raise ValueError(f"Khách {phone} chưa có đơn")

    return order_codes.copy()


def top_medicine(book, phone_text):
    """Tìm thuốc khách mua nhiều nhất."""
    phone = _normalize_phone(phone_text)

    order_codes = book["by_phone"].get(phone, [])

    if not order_codes:
        raise ValueError(f"Khách {phone} chưa có đơn")

    totals = {}

    # Cộng số lượng từng loại thuốc
    for order_code in order_codes:
        items = book["orders"][order_code]["items"]

        for medicine, quantity in items:
            totals[medicine] = totals.get(medicine, 0) + quantity

    # Tìm thuốc có tổng số lượng lớn nhất
    best_medicine = None
    best_quantity = -1

    for medicine, quantity in totals.items():
        if quantity > best_quantity:
            best_medicine = medicine
            best_quantity = quantity

    return best_medicine, best_quantity


def cancel_order(book, order_text):
    """Hủy đơn và trả về số điện thoại khách."""
    order_code = str(order_text).strip().upper()

    order = book["orders"].get(order_code)

    if order is None:
        raise ValueError(f"Không có đơn {order_code}")

    phone = order["phone"]

    # Xóa đơn khỏi dict orders
    del book["orders"][order_code]

    # Xóa mã đơn khỏi danh sách của khách
    book["by_phone"][phone].remove(order_code)

    # Nếu khách không còn đơn thì xóa khỏi by_phone
    if not book["by_phone"][phone]:
        del book["by_phone"][phone]

    return phone
