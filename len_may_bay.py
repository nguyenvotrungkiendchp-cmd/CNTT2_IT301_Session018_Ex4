"""Thu tu len may bay Vietjet Air theo nhom uu tien va hang ghe."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Co san. Du lieu mau theo thu tu check-in."""
    return [
        ["VJ1001", "Thường", "12C"],
        ["VJ1002", "SkyBoss", "2A"],
        ["VJ1003", "Thường", "31F"],
        ["VJ1004", "Hỗ trợ đặc biệt", "18B"],
        ["VJ1005", "Thường", "31A"],
        ["VJ1006", "SkyBoss", "1C"],
    ]


def parse_seat(text):
    """Kiem tra ghe va tra ve (hang, chu ghe)."""
    message = "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F"

    if not isinstance(text, str):
        raise ValueError(message)

    seat = text.strip().upper()
    if len(seat) < 2 or len(seat) > 3:
        raise ValueError(message)

    row_text = seat[:-1]
    letter = seat[-1]

    if not row_text.isdigit() or letter not in "ABCDEF":
        raise ValueError(message)

    row = int(row_text)
    if row < 1 or row > 40:
        raise ValueError(message)

    return row, letter


def group_rank(name):
    """Tra ve thu hang nhom tu 0 den 2, khong phan biet hoa thuong."""
    if not isinstance(name, str):
        raise ValueError(
            "Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường"
        )

    normalized = name.strip().casefold()
    for rank, group in enumerate(GROUPS):
        if normalized == group.casefold():
            return rank

    raise ValueError(
        "Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường"
    )


def check_in(passengers, ticket, group, seat):
    """Kiem tra thong tin va them hanh khach vao danh sach."""
    if not isinstance(ticket, str):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    ticket_code = ticket.strip().upper()
    if (len(ticket_code) != 6 or ticket_code[:2] != "VJ"
            or not ticket_code[2:].isdigit()):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    rank = group_rank(group)
    normalized_group = GROUPS[rank]

    row, letter = parse_seat(seat)
    normalized_seat = str(row) + letter

    for passenger in passengers:
        if passenger[0].strip().upper() == ticket_code:
            raise ValueError("Hành khách đã check-in: " + ticket_code)

    for passenger in passengers:
        if passenger[2].strip().upper() == normalized_seat:
            raise ValueError("Ghế " + normalized_seat + " đã có người")

    passengers.append([ticket_code, normalized_group, normalized_seat])
    return ticket_code


def boarding_order(passengers):
    """Tra ve ban sao da sap xep bang insertion sort."""
    result = [passenger[:] for passenger in passengers]

    for i in range(1, len(result)):
        current = result[i]
        current_row, current_letter = parse_seat(current[2])
        current_key = (
            group_rank(current[1]),
            -current_row,
            current_letter,
        )

        j = i - 1
        while j >= 0:
            previous = result[j]
            previous_row, previous_letter = parse_seat(previous[2])
            previous_key = (
                group_rank(previous[1]),
                -previous_row,
                previous_letter,
            )

            if previous_key <= current_key:
                break

            result[j + 1] = result[j]
            j -= 1

        result[j + 1] = current

    return result


def board(passengers, k_text):
    """Moi k khach dau danh sach va xoa khoi danh sach cho."""
    total = len(passengers)

    try:
        if not isinstance(k_text, str):
            raise ValueError
        k = int(k_text.strip())
    except (ValueError, TypeError):
        raise ValueError(f"Số khách phải từ 1 đến {total}")

    if k < 1 or k > total:
        raise ValueError(f"Số khách phải từ 1 đến {total}")

    ordered = boarding_order(passengers)
    invited = ordered[:k]
    invited_codes = [passenger[0] for passenger in invited]
    invited_set = set(invited_codes)

    passengers[:] = [
        passenger for passenger in passengers
        if passenger[0] not in invited_set
    ]

    return invited_codes
