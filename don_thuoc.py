"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang: tạo đơn, tra đơn của khách, thuốc mua nhiều nhất, hủy đơn."""

import re

PHONE_PATTERN = re.compile(r"^0\d{9}$")
ITEM_PATTERN = re.compile(r"^([A-Za-z0-9]{2,8})\s+[xX](\d+)$")


def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (("0912345678", "PARA x2, VITC x1"), ("0987654321", "AMOX x1"), ("0912345678", "VITC x3")):
        add_order(book, phone, items)
    return book


def _normalize_phone(phone_text):
    """Bỏ khoảng trắng và kiểm tra số điện thoại 10 chữ số, bắt đầu bằng 0."""
    phone = "".join(phone_text.split())
    if not PHONE_PATTERN.fullmatch(phone):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    return phone


def parse_items(text):
    """List (mã thuốc, số lượng) từ chuỗi kiểu "PARA x2, VITC x1"."""
    items = []
    seen = set()
    for raw_part in text.split(","):
        part = raw_part.strip()
        match = ITEM_PATTERN.fullmatch(part)
        if not match:
            raise ValueError(f"Dòng thuốc sai dạng: {part}")
        code = match.group(1).upper()
        quantity = int(match.group(2))
        if not (1 <= quantity <= 10):
            raise ValueError(f"Dòng thuốc sai dạng: {part}")
        if code in seen:
            raise ValueError(f"Thuốc lặp trong đơn: {code}")
        seen.add(code)
        items.append((code, quantity))
    return items


def add_order(book, phone_text, items_text):
    """Tạo đơn mới; trả mã đơn DTxxxx."""
    phone = _normalize_phone(phone_text)
    items = parse_items(items_text)
    order_id = f"DT{book['next']:04d}"
    book["next"] += 1
    book["orders"][order_id] = {"phone": phone, "items": items}
    book["by_phone"].setdefault(phone, []).append(order_id)
    return order_id


def orders_of(book, phone_text):
    """List mã đơn của khách theo thứ tự tạo."""
    phone = _normalize_phone(phone_text)
    order_ids = book["by_phone"].get(phone)
    if not order_ids:
        raise ValueError(f"Khách {phone} chưa có đơn")
    return list(order_ids)


def top_medicine(book, phone_text):
    """(mã thuốc, tổng số lượng) khách mua nhiều nhất; bằng nhau thì thuốc xuất hiện trước."""
    order_ids = orders_of(book, phone_text)
    totals = {}
    for order_id in order_ids:
        for code, quantity in book["orders"][order_id]["items"]:
            totals[code] = totals.get(code, 0) + quantity
    best_code = None
    best_total = -1
    for code, total in totals.items():
        if total > best_total:
            best_code = code
            best_total = total
    return (best_code, best_total)


def cancel_order(book, order_text):
    """Hủy đơn; trả số điện thoại của đơn."""
    order_id = order_text.strip().upper()
    order = book["orders"].pop(order_id, None)
    if order is None:
        raise ValueError(f"Không có đơn {order_id}")
    phone = order["phone"]
    order_ids = book["by_phone"].get(phone)
    if order_ids is not None:
        order_ids.remove(order_id)
        if not order_ids:
            del book["by_phone"][phone]
    return phone