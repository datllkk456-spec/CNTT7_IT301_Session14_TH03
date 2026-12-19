
"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang:
tạo đơn, tra đơn của khách, thuốc mua nhiều nhất, hủy đơn.
"""

import re


PHONE_ERROR = "Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0"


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
    """List (mã thuốc, số lượng) từ chuỗi thuốc."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Đơn thuốc phải có ít nhất một loại thuốc")

    result = []
    seen = set()

    for part in text.split(","):
        line = part.strip()

        match = re.fullmatch(
            r"([A-Za-z0-9]{2,8})\s*x\s*(\d+)",
            line,
            re.IGNORECASE
        )

        if not match:
            raise ValueError(f"Dòng thuốc sai dạng: {line}")

        code = match.group(1).upper()
        quantity = int(match.group(2))

        if not 1 <= quantity <= 10:
            raise ValueError(f"Số lượng phải từ 1 đến 10: {quantity}")

        if code in seen:
            raise ValueError(f"Thuốc lặp trong đơn: {code}")

        seen.add(code)
        result.append((code, quantity))

    return result


def add_order(book, phone_text, items_text):
    """Tạo đơn mới; trả mã đơn DTxxxx."""

    # Kiểm tra số điện thoại
    phone = str(phone_text).strip()

    if not re.fullmatch(r"0\d{9}", phone):
        raise ValueError(PHONE_ERROR)

    # Kiểm tra toàn bộ dòng thuốc trước khi tạo mã đơn
    items = parse_items(items_text)

    order_id = f"DT{book['next']:04d}"

    # Lưu đơn theo mã đơn
    book["orders"][order_id] = {
        "phone": phone,
        "items": items
    }

    # Gom mã đơn theo số điện thoại
    book["by_phone"].setdefault(phone, []).append(order_id)

    # Tăng mã đơn sau khi tạo thành công
    book["next"] += 1

    return order_id


def orders_of(book, phone_text):
    """List mã đơn của khách theo thứ tự tạo."""

    phone = str(phone_text).strip()

    if not re.fullmatch(r"0\d{9}", phone):
        raise ValueError(PHONE_ERROR)

    order_ids = book["by_phone"].get(phone)

    if not order_ids:
        raise LookupError(f"Khách {phone} chưa có đơn")

    return order_ids.copy()


def top_medicine(book, phone_text):
    """(mã thuốc, tổng số lượng) khách mua nhiều nhất."""

    order_ids = orders_of(book, phone_text)

    totals = {}

    # Cộng số lượng thuốc qua tất cả đơn của khách
    for order_id in order_ids:
        order = book["orders"][order_id]

        for code, quantity in order["items"]:
            totals[code] = totals.get(code, 0) + quantity

    # Tìm thuốc có tổng số lượng cao nhất
    highest = max(totals.values())

    # Lấy thuốc xuất hiện trước nếu bằng số lượng
    for code, quantity in totals.items():
        if quantity == highest:
            return code, quantity


def cancel_order(book, order_text):
    """Hủy đơn; trả số điện thoại của đơn."""

    order_id = str(order_text).strip().upper()

    order = book["orders"].get(order_id)

    if order is None:
        raise LookupError(f"Không có đơn {order_id}")

    phone = order["phone"]

    # Xóa đơn trong dict orders
    del book["orders"][order_id]

    # Xóa mã đơn trong danh sách của khách
    book["by_phone"][phone].remove(order_id)

    # Nếu khách không còn đơn thì xóa khách
    if not book["by_phone"][phone]:
        del book["by_phone"][phone]

    return phone
