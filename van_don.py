
"""Nghiệp vụ kiểm tra mã vận đơn tại bưu cục J&T Express.

Mã vận đơn gồm "JT" và 10 chữ số; chữ số cuối là chữ số kiểm tra theo thuật toán Luhn.
Các hàm xử lý chuỗi và list viết bằng đệ quy, không dùng vòng lặp.
"""

SAMPLE_PARCELS = [
    ["JT8402193752", "Nguyễn Hoài An"],
    ["JT5120064380", "Trần Bảo Ngọc"],
    ["JT7301182643", "Lê Quốc Huy"]
]


def make_parcels():
    """Có sẵn. Trả về bản sao danh sách đơn đã nhận."""
    return [p[:] for p in SAMPLE_PARCELS]


def clean(text):
    """Bỏ dấu cách, dấu gạch ngang và chuyển chữ thường thành chữ hoa."""
    if text == "":
        return ""
    char = text[0]
    if char == " " or char == "-":
        return clean(text[1:])
    return char.upper() + clean(text[1:])


def luhn_sum(digits, double):
    """Tính tổng Luhn bằng đệ quy, xét từ phải sang trái."""
    if digits == "":
        return 0
    digit = int(digits[-1])
    if double:
        digit = digit * 2
        if digit > 9:
            digit -= 9
    return digit + luhn_sum(digits[:-1], not double)


def check_digit(body):
    """Tính chữ số kiểm tra cho 9 chữ số đầu."""
    def find_digit(number):
        if number == 10:
            return 0
        total = luhn_sum(body + str(number), False)
        if total % 10 == 0:
            return number
        return find_digit(number + 1)
    return find_digit(0)


def normalize(text):
    """Làm sạch và kiểm tra định dạng mã vận đơn."""
    code = clean(text)
    if len(code) != 12 or code[:2] != "JT" or not code[2:].isdigit():
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")
    return code


def is_valid(code):
    """Kiểm tra chữ số cuối của mã vận đơn."""
    return luhn_sum(code[2:], False) % 10 == 0


def invalid_codes(codes):
    """Lọc các mã sai, giữ thứ tự ban đầu."""
    if codes == []:
        return []
    original = codes[0].strip()
    try:
        code = normalize(original)
        if not is_valid(code):
            return [original] + invalid_codes(codes[1:])
        return invalid_codes(codes[1:])

    except ValueError:
        return [original] + invalid_codes(codes[1:])

def exists(parcels, code, index=0):
    """Kiểm tra mã đã tồn tại trong danh sách bằng đệ quy."""
    if index == len(parcels):
        return False
    if parcels[index][0] == code:
        return True
    return exists(parcels, code, index + 1)

def receive(parcels, code_text, name):
    """Nhận đơn mới vào cuối danh sách."""
    code = normalize(code_text)
    if not is_valid(code):
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")
    if exists(parcels, code):
        raise ValueError(f"Mã {code} đã được nhận")
    if name.strip() == "":
        raise ValueError("Người nhận không được để trống")
    parcel = [code, name.strip()]
    parcels.append(parcel)

    return parcel
