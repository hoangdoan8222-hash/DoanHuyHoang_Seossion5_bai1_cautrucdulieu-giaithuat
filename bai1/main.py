from bai1.kiem_tra import total_points, count_big, largest, tier

SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]


def format_money(amount):
    """Dinh dang so tien theo dau cham phan tach hang nghin."""
    return f"{amount:,}".replace(",", ".") + "đ"


def read_integer(prompt):
    """Doc mot so nguyen; tra ve None neu du lieu khong hop le."""
    raw_value = input(prompt).strip()
    try:
        return int(raw_value)
    except ValueError:
        return None


def show_history(bills):
    """In lich su hoa don va tong diem, hang the."""
    if not bills:
        print("Chua co hoa don nao.")
        return

    for index, bill in enumerate(bills, start=1):
        print(f"{index}. {format_money(bill)}")

    points = total_points(bills)
    print(f"Diem: {points} - Hang: {tier(points)}")


def add_bill(bills):
    """Kiem tra va them mot hoa don vao cuoi danh sach."""
    amount = read_integer("So tien hoa don (dong): ")
    if amount is None or not 1000 <= amount <= 5_000_000:
        print("Loi: So tien phai la so nguyen tu 1.000 den 5.000.000")
        return

    bills.append(amount)
    points = total_points(bills)
    print(f"Da them hoa don {format_money(amount)}. Diem moi: {points}.")


def show_big_bill_count(bills):
    """Doc nguong va dem hoa don dat nguong."""
    threshold = read_integer("Nguong (dong): ")
    if threshold is None or threshold <= 0:
        print("Loi: Nguong phai la so nguyen duong")
        return

    count = count_big(bills, threshold)
    print(f"Co {count} hoa don tu {format_money(threshold)} tro len.")


def show_largest_bill(bills):
    """In hoa don lon nhat hoac thong bao danh sach rong."""
    result = largest(bills)
    if result is None:
        print("Chua co hoa don nao.")
    else:
        print(f"Hoa don lon nhat: {format_money(result)}")


def print_menu():
    """Hien thi menu chinh."""
    print("===== HIGHLANDS COFFEE - THE THANH VIEN =====")
    print("1. Xem lich su va diem")
    print("2. Them hoa don")
    print("3. Dem hoa don lon")
    print("4. Hoa don lon nhat")
    print("5. Thoat")


def main():
    """Vong lap dieu khien chuong trinh."""
    bills = SAMPLE_BILLS.copy()

    while True:
        print_menu()
        choice = input("Chon chuc nang (1-5): ").strip()

        if choice == "1":
            show_history(bills)
        elif choice == "2":
            add_bill(bills)
        elif choice == "3":
            show_big_bill_count(bills)
        elif choice == "4":
            show_largest_bill(bills)
        elif choice == "5":
            print("Cam on quy khach. Hen gap lai!")
            break
        else:
            print("Lua chon khong hop le, vui long nhap so tu 1 den 5.")
        print()