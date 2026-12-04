import subprocess
import sys

from bai1.kiem_tra import total_points, count_big, largest, tier


def run_unit_checks():
    """Kiem tra ket qua cac ham va cac truong hop bien."""
    sample = [45000, 120000, 59000]
    original = sample.copy()

    assert total_points(sample) == 21
    assert sample == original
    assert total_points([]) == 0
    assert total_points([9999, 10000]) == 1

    assert count_big(sample, 59000) == 2
    assert count_big([], 1000) == 0
    assert count_big(sample, 999999) == 0

    assert largest(sample) == 120000
    assert largest([7]) == 7
    assert largest([]) is None

    assert tier(0) == "Thanh vien"
    assert tier(50) == "Bac"
    assert tier(100) == "Vang"
    assert tier(200) == "Kim cuong"


def run_cli_check():
    """Chay main.py voi chuoi input gom ca truong hop dung va sai."""
    user_input = "\n".join([
        "1",          
        "2", "abc",   
        "2", "999", 
        "2", "95000", 
        "3", "0",  
        "3", "60000", 
        "4",         
        "9",         
        "5",        
        ""
    ])

    result = subprocess.run(
        [sys.executable, "main.py"],
        input=user_input,
        text=True,
        capture_output=True,
        timeout=10,
        check=False,
    )

    output = result.stdout
    expected_messages = [
        "Diem: 51 - Hang: Bac",
        "Loi: So tien phai la so nguyen tu 1.000 den 5.000.000",
        "Da them hoa don 95.000đ. Diem moi: 60.",
        "Loi: Nguong phai la so nguyen duong",
        "Co 4 hoa don tu 60.000đ tro len.",
    ]

    assert result.returncode == 0, result.stderr
    for message in expected_messages:
        assert message in output, f"Thieu thong bao: {message}"