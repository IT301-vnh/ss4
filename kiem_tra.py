
from dinh_dang_tien import format_money, receipt_line


def test_format_money():
    assert format_money(0) == "0"
    assert format_money(7) == "7"
    assert format_money(950) == "950"
    assert format_money(1000) == "1.000"
    assert format_money(1005) == "1.005"
    assert format_money(45000) == "45.000"
    assert format_money(1234567) == "1.234.567"
    assert format_money(1000005) == "1.000.005"
    assert format_money(2500000000) == "2.500.000.000"
    assert format_money(-1500000) == "-1.500.000"
    assert format_money(-999) == "-999"


def test_receipt_line():
    assert receipt_line("  Nguyễn   Văn An  ", 1005000) == (
        "Chuyển tiền cho Nguyễn Văn An: 1.005.000đ"
    )

    assert receipt_line("     ", 20000) == (
        "Chuyển tiền cho Không rõ người nhận: 20.000đ"
    )

    assert receipt_line("Nguyen Van B", 5000) == (
        "Chuyển tiền cho Nguyen Van B: 5.000đ"
    )


def test_all():
    test_format_money()
    test_receipt_line()

    print("Muc 1: Kiem tra format_money thanh cong!")
    print("Muc 2: Kiem tra receipt_line thanh cong!")
    print("Tat ca cac test deu thanh cong!")


if __name__ == "__main__":
    test_all()
