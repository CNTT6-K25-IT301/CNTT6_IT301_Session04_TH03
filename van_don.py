
"""Nghiệp vụ kiểm tra mã vận đơn tại bưu cục J&T Express.

Mã vận đơn gồm "JT" và 10 chữ số; chữ số cuối là chữ số kiểm tra theo thuật toán Luhn:
đi từ chữ số cuối sang trái, gấp đôi các chữ số ở vị trí thứ 2, 4, 6... (nếu được số lớn hơn 9 thì trừ 9), cộng tất cả;
mã đúng khi tổng chia hết cho 10. Các hàm xử lý chuỗi và list viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

SAMPLE_PARCELS = [
    ["JT8402193752", "Nguyễn Hoài An"],
    ["JT5120064380", "Trần Bảo Ngọc"],
    ["JT7301182643", "Lê Quốc Huy"]
]


def make_parcels():
    """Trả về bản sao danh sách đơn đã nhận."""
    return [p[:] for p in SAMPLE_PARCELS]


def clean(text):
    """Bỏ dấu cách, dấu gạch ngang và chuyển chữ thường thành chữ hoa bằng đệ quy."""
    if text == "":
        return ""

    first_char = text[0]
    remaining = text[1:]

    if first_char == " " or first_char == "-":
        return clean(remaining)

    return first_char.upper() + clean(remaining)


def luhn_sum(digits, double):
    """Tính tổng Luhn bằng đệ quy từ phải sang trái."""
    if digits == "":
        return 0

    last_digit = int(digits[-1])

    if double:
        last_digit *= 2

        if last_digit > 9:
            last_digit -= 9

    return last_digit + luhn_sum(digits[:-1], not double)


def check_digit(body):
    """Tính chữ số kiểm tra cho 9 chữ số đầu."""
    total = luhn_sum(body, True)
    return (10 - total % 10) % 10


def normalize(text):
    """Làm sạch và kiểm tra định dạng mã vận đơn."""
    cleaned_code = clean(text)

    if (
        len(cleaned_code) != 12
        or cleaned_code[:2] != "JT"
        or not cleaned_code[2:].isdigit()
    ):
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")

    return cleaned_code


def is_valid(code):
    """Kiểm tra chữ số kiểm tra của mã đã đúng định dạng."""
    return luhn_sum(code[2:], False) % 10 == 0


def invalid_codes(codes):
    """Trả về các mã sai theo đúng thứ tự ban đầu bằng đệ quy."""
    if codes == []:
        return []

    original_code = codes[0].strip()
    remaining_codes = codes[1:]

    try:
        normalized_code = normalize(original_code)

        if is_valid(normalized_code):
            current_invalid = []
        else:
            current_invalid = [original_code]

    except ValueError:
        current_invalid = [original_code]

    return current_invalid + invalid_codes(remaining_codes)


def receive(parcels, code_text, name):
    """Kiểm tra và nhận đơn vận chuyển mới."""
    normalized_code = normalize(code_text)

    if not is_valid(normalized_code):
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")

    def find_parcel(index):
        if index >= len(parcels):
            return False

        if parcels[index][0] == normalized_code:
            return True

        return find_parcel(index + 1)

    if find_parcel(0):
        raise ValueError("Mã " + normalized_code + " đã được nhận")

    clean_name = name.strip()

    if clean_name == "":
        raise ValueError("Người nhận không được để trống")

    new_parcel = [normalized_code, clean_name]
    parcels.append(new_parcel)

    return new_parcel
