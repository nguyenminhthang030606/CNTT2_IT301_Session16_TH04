"""Thứ tự lên máy bay của Vietjet Air."""

import re

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"],
            ["VJ1003", "Thường", "31F"], ["VJ1004", "Hỗ trợ đặc biệt", "18B"],
            ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    seat = text.strip().upper()
    match = re.fullmatch(r"([0-9]{1,2})([A-F])", seat)

    if match is None:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")

    row = int(match.group(1))
    letter = match.group(2)

    if not 1 <= row <= 40:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")

    return row, letter


def group_rank(name):
    name = name.strip().lower()

    for i in range(len(GROUPS)):
        if GROUPS[i].lower() == name:
            return i

    raise ValueError(
        "Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường"
    )


def check_in(passengers, ticket, group, seat):
    ticket = ticket.strip().upper()

    if not re.fullmatch(r"VJ[0-9]{4}", ticket):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    for passenger in passengers:
        if passenger[0] == ticket:
            raise ValueError(f"Hành khách đã check-in: {ticket}")

    group = GROUPS[group_rank(group)]

    row, letter = parse_seat(seat)
    seat = f"{row}{letter}"

    for passenger in passengers:
        if passenger[2] == seat:
            raise ValueError(f"Ghế {seat} đã có người")

    passengers.append([ticket, group, seat])

    return ticket


def passenger_key(passenger):
    row, letter = parse_seat(passenger[2])

    return group_rank(passenger[1]), -row, letter


def boarding_order(passengers):
    # Sao chép từng hành khách
    a = [passenger[:] for passenger in passengers]

    # Insertion sort
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1

        while j >= 0 and passenger_key(a[j]) > passenger_key(key):
            a[j + 1] = a[j]
            j -= 1

        a[j + 1] = key

    return a


def board(passengers, k_text):
    n = len(passengers)

    try:
        k = int(k_text)
    except ValueError:
        raise ValueError(f"Số khách phải từ 1 đến {n}")

    if not 1 <= k <= n:
        raise ValueError(f"Số khách phải từ 1 đến {n}")

    ordered = boarding_order(passengers)
    tickets = [passenger[0] for passenger in ordered[:k]]
    invited = set(tickets)

    # Xóa khách được mời, giữ thứ tự của khách còn lại
    passengers[:] = [
        passenger for passenger in passengers
        if passenger[0] not in invited
    ]

    return tickets