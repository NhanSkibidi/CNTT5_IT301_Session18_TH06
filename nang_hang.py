"""Danh sách chờ nâng hạng ghế của Vietnam Airlines: xếp ưu tiên theo nhiều tiêu chí bằng một khóa tuple."""

TIERS = ("Bạch kim", "Vàng", "Titan", "Bạc", "Thường")  # thứ tự ưu tiên giảm dần
TIER_RANK = {name: k for k, name in enumerate(TIERS)}    # Bạch kim -> 0, ..., Thường -> 4


def make_waitlist():
    """Có sẵn. Dữ liệu mẫu: list (mã, tên, hạng thẻ, điểm tích lũy, giờ check-in) theo thứ tự đăng ký chờ."""
    return [("VN1001", "An", "Bạc", 52000, "06:40"), ("VN1002", "Bình", "Vàng", 88000, "06:55"),
            ("VN1003", "Chi", "Bạch kim", 150000, "07:20"), ("VN1004", "Dũng", "Vàng", 88000, "06:30"),
            ("VN1005", "Giang", "Titan", 61000, "06:10"), ("VN1006", "Hà", "Thường", 0, "06:05"),
            ("VN1007", "Khánh", "Vàng", 120000, "07:05")]


def check_tier(text):
    """Chuẩn hóa hạng thẻ (không phân biệt hoa thường, bỏ khoảng trắng thừa); trả tên đúng trong TIERS."""
    normalized = " ".join(text.strip().casefold().split())
    for tier in TIERS:
        if normalized == " ".join(tier.strip().casefold().split()):
            return tier
    raise ValueError("Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường")


def add_passenger(waitlist, code, name, tier_text, points_text, time_text):
    """Thêm hành khách vào cuối danh sách chờ; trả mã. Kiểm tra theo thứ tự: mã, trùng mã, tên, hạng, điểm, giờ."""
    normalized_code = code.strip().upper()
    if len(normalized_code) != 6 or not normalized_code.startswith("VN") \
            or not normalized_code[2:].isdigit():
        raise ValueError("Mã hành khách phải có dạng VN và 4 chữ số")
    if any(row[0].upper() == normalized_code for row in waitlist):
        raise ValueError("Hành khách đã trong danh sách chờ: " + normalized_code)

    normalized_name = name.strip()
    if not normalized_name:
        raise ValueError("Tên hành khách không được để trống")

    tier = check_tier(tier_text)

    points_text = points_text.strip()
    if not points_text.isdigit():
        raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10000000")
    points = int(points_text)
    if points < 0 or points > 10000000:
        raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10000000")

    time_text = time_text.strip()
    if len(time_text) != 5 or time_text[2] != ":" \
            or not time_text[:2].isdigit() or not time_text[3:].isdigit():
        raise ValueError("Giờ check-in phải có dạng HH:MM")
    hour = int(time_text[:2])
    minute = int(time_text[3:])
    if hour > 23 or minute > 59:
        raise ValueError("Giờ check-in phải có dạng HH:MM")

    waitlist.append((normalized_code, normalized_name, tier, points, time_text))
    return normalized_code


def priority_list(waitlist):
    """List MỚI theo thứ tự ưu tiên: hạng thẻ cao trước, điểm cao trước, check-in sớm trước, mã nhỏ trước.

    Một lần sorted với khóa tuple; hạng thẻ so bằng TIER_RANK, không so chuỗi tên hạng; không sửa waitlist.
    """
    return sorted(
        waitlist,
        key=lambda passenger: (
            TIER_RANK[passenger[2]],
            -passenger[3],
            passenger[4],
            passenger[0],
        ),
    )


def upgrade(waitlist, seats_text):
    """Cấp k ghế hạng Thương gia cho k người đầu danh sách ưu tiên: xóa họ khỏi waitlist, trả list người được cấp."""
    if not waitlist:
        raise ValueError("Danh sách chờ đang trống")
    seats_text = seats_text.strip()
    if not seats_text.isdigit():
        raise ValueError("Số ghế phải từ 1 đến %d" % len(waitlist))
    seats = int(seats_text)
    if seats < 1 or seats > len(waitlist):
        raise ValueError("Số ghế phải từ 1 đến %d" % len(waitlist))

    selected = priority_list(waitlist)[:seats]
    selected_codes = {passenger[0] for passenger in selected}
    waitlist[:] = [passenger for passenger in waitlist if passenger[0] not in selected_codes]
    return selected
