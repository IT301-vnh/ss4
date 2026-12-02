
def format_money(amount):
    # Xu ly so am truoc khi de quy
    if amount < 0:
        return "-" + format_money(-amount)

    # Truong hop co so: so tien nho hon 1000
    if amount < 1000:
        return str(amount)

    # Phan dau: tat ca chu so tru ba chu so cuoi
    first_part = amount // 1000

    # Ba chu so cuoi
    last_part = amount % 1000

    # Phan dau duoc dinh dang de quy
    formatted_first = format_money(first_part)

    # Dam bao nhom cuoi luon co du 3 chu so
    if last_part < 10:
        formatted_last = "00" + str(last_part)
    elif last_part < 100:
        formatted_last = "0" + str(last_part)
    else:
        formatted_last = str(last_part)

    # Ghep hai phan bang dau cham
    return formatted_first + "." + formatted_last


def receipt_line(name, amount):
    # Loai bo khoang trang thua dau, cuoi va giua cac tu
    name = " ".join(name.split())

    # Neu ten trong thi su dung ten mac dinh
    if name == "":
        name = "Không rõ người nhận"

    return "Chuyển tiền cho " + name + ": " + format_money(amount) + "đ"


if __name__ == "__main__":
    print(format_money(0))
    print(format_money(950))
    print(format_money(1000))
    print(format_money(1005))
    print(format_money(45000))
    print(format_money(1234567))
    print(format_money(1000005))
    print(format_money(2500000000))
    print(format_money(-1500000))

    print(receipt_line("  Nguyễn   Văn An  ", 1005000))
    print(receipt_line("     ", 20000))
