"""Tính cước taxi Vinasun theo bậc quãng đường: tra bậc bằng bisect, cước lũy tiến theo từng bậc."""
from bisect import bisect_left

LIMITS = [10, 100, 300]  # ngưỡng bậc theo đơn vị 0,1 km: đến 1 km, đến 10 km, đến 30 km, trên 30 km
RATES = {"4": [12000, 15800, 13600, 11000], "7": [13000, 17600, 15000, 12400]}  # đồng/km mỗi bậc
NAMES = {"4": "xe 4 chỗ", "7": "xe 7 chỗ"}
KM_ERROR = "Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân"


def money(value):
    """Có sẵn. 188200 -> "188.200đ"."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def show_km(tenths):
    """Có sẵn. 125 -> "12.5 km"."""
    return "%d.%d km" % (tenths // 10, tenths % 10)


def check_car(text):
    """Loại xe "4" hoặc "7"; trả chuỗi đã bỏ khoảng trắng."""
    car = text.strip()
    if car not in RATES:
        raise ValueError("Loại xe phải là 4 hoặc 7")
    return car


def parse_km(text):
    """Đọc quãng đường "12.5" (tối đa một chữ số thập phân, 0.1 đến 999.9); trả số nguyên theo đơn vị 0,1 km."""
    text = text.strip()
    whole, dot, decimal = text.partition(".")
    if not text.isascii() or not whole.isdigit():
        raise ValueError(KM_ERROR)
    if dot and (len(decimal) != 1 or not decimal.isdigit()):
        raise ValueError(KM_ERROR)

    # Ghép chữ số phần mười vào phần nguyên, ví dụ 12.5 thành 125, 10 thành 100.
    digits = (whole + (decimal or "0")).lstrip("0")
    # Sau khi bỏ số 0 ở đầu, giá trị hợp lệ nằm trong khoảng 1 đến 9999.
    if not digits or len(digits) > 4:
        raise ValueError(KM_ERROR)
    return int(digits)


def tier_of(tenths):
    """Bậc (0 đến 3) của quãng đường; ngưỡng thuộc bậc dưới ("đến 10 km" gồm 10 km). Dùng bisect, không if."""
    return bisect_left(LIMITS, tenths)


def _fare_for_tier(rates, tenths, last):
    """Tính các bậc đã đi hết, sau đó cộng phần còn lại ở bậc cuối."""
    total = 0
    start = 0
    for i in range(last):
        end = LIMITS[i]
        total += (end - start) * rates[i] // 10
        start = end
    return total + (tenths - start) * rates[last] // 10


def fare(car, tenths):
    """Cước lũy tiến (đồng): mỗi bậc tính phần quãng đường nằm trong bậc đó nhân đơn giá của bậc."""
    rates = RATES[check_car(car)]
    return _fare_for_tier(rates, tenths, tier_of(tenths))


def many_trips(car, text):
    """Đọc "12.5; 0.8; 31" (bỏ phần rỗng); trả list (quãng đường, bậc, cước). Sai một chuyến thì báo "Chuyến thứ <k>: <lỗi>"."""
    rates = RATES[check_car(car)]
    trips = []
    for part in text.split(";"):
        if not part.strip():
            continue
        try:
            tenths = parse_km(part)
        except ValueError as error:
            # Các ô trống không được tính vào số thứ tự chuyến.
            raise ValueError(f"Chuyến thứ {len(trips) + 1}: {error}") from error

        tier = tier_of(tenths)
        cost = _fare_for_tier(rates, tenths, tier)
        trips.append((tenths, tier, cost))

    if not trips:
        raise ValueError("Chưa nhập chuyến nào")
    return trips
