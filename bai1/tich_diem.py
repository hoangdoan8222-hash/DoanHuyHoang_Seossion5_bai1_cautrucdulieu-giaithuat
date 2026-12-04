def tier(points):
    """Tra ve hang the dua tren tong diem."""
    if points >= 200:
        return "Kim cuong"
    if points >= 100:
        return "Vang"
    if points >= 50:
        return "Bac"
    return "Thanh vien"


def total_points(bills):
    """Tinh tong diem bang de quy, khong thay doi danh sach goc."""
    if not bills:
        return 0
    return bills[0] // 10000 + total_points(bills[1:])


def count_big(bills, threshold):
    """Dem so hoa don co gia tri lon hon hoac bang nguong."""
    if not bills:
        return 0
    current = 1 if bills[0] >= threshold else 0
    return current + count_big(bills[1:], threshold)