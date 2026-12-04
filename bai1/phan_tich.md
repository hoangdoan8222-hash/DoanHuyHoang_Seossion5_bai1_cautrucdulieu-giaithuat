# 1. PHAN TICH INPUT / OUTPUT

# 1: Xem lich su va diem

- Input: Khong can nhap du lieu.
- Output:
  - Hien thi danh sach hoa don theo thu tu cu truoc, moi sau.
  - Tinh tong diem cua tat ca hoa don.
  - Hien thi hang the tuong ung voi tong diem.

Vi du:
- Tong diem: 51.
- Hang the: Bac.

Truong hop dac biet:
- Neu danh sach rong, hien thi: "Chua co hoa don nao."
- Tong diem bang 0.

# 2: Them hoa don

- Input: So tien hoa don (dong).
- Dieu kien:
  - So tien phai la so nguyen.
  - Gia tri tu 1.000 den 5.000.000 dong.
- Output:
  - Them hoa don vao cuoi danh sach.
  - Tinh lai tong diem.
  - Hien thi thong bao them thanh cong.

Truong hop loi:
- Neu khong phai so nguyen hoac ngoai pham vi cho phep, hien thi:
  "Loi: So tien phai la so nguyen tu 1.000 den 5.000.000"
- Khong them hoa don neu du lieu sai.

# 3: Dem hoa don lon

- Input: Nguong so tien.
- Dieu kien:
  - Nguong phai la so nguyen duong.
- Output:
  - Dem so hoa don co gia tri lon hon hoac bang nguong.
  - Hien thi tong so hoa don tim duoc.

Truong hop loi:
- Neu nguong khong phai so nguyen duong, hien thi:
  "Loi: Nguong phai la so nguyen duong"

# 4: Hoa don lon nhat

- Input: Khong can nhap.
- Output:
  - Tim va hien thi hoa don co gia tri lon nhat.
- Truong hop danh sach rong:
  - Ham largest tra ve None.
  - Hien thi: "Chua co hoa don nao."

# 5: Thoat

- Input: Lua chon 5.
- Output:
  - Hien thi: "Cam on quy khach. Hen gap lai!"
  - Ket thuc chuong trinh.

## 2. LUONG HOAT DONG CUA CHUONG TRINH

Buoc 1: Khoi tao danh sach hoa don SAMPLE_BILLS.

Buoc 2: Hien thi menu chinh gom 5 chuc nang.

Buoc 3: Nguoi dung nhap lua chon.

Buoc 4: Xu ly theo lua chon:

- Chon 1: Hien thi lich su hoa don, tong diem va hang the.
- Chon 2: Nhap so tien, kiem tra du lieu va them hoa don.
- Chon 3: Nhap nguong va dem hoa don dat dieu kien.
- Chon 4: Tim hoa don co gia tri lon nhat.
- Chon 5: In loi cam on va ket thuc chuong trinh.

Buoc 5: Neu lua chon khong hop le, hien thi thong bao loi va yeu cau nhap lai.

Buoc 6: Lap lai menu cho den khi nguoi dung chon thoat.

## 3. PHAN TICH CAC HAM DE QUY

# 1. Ham total_points(bills)

Muc dich:
- Tinh tong diem cua tat ca hoa don.
- Moi hoa don duoc tinh diem bang phep chia nguyen cho 10.000.

Truong hop co so:
- Neu danh sach rong, tra ve 0.

Buoc de quy:
- Lay phan tu dau tien cua danh sach.
- Tinh diem cua hoa don dau tien bang bills[0] // 10000.
- Goi lai ham total_points voi phan danh sach con lai bills[1:].
- Cong diem cua hoa don dau tien voi tong diem cua phan con lai.

# 2. Ham count_big(bills, threshold)

Muc dich:
- Dem so hoa don co gia tri lon hon hoac bang nguong.

Truong hop co so:
- Neu danh sach rong, tra ve 0.

Buoc de quy:
- Kiem tra phan tu dau tien co lon hon hoac bang nguong hay khong.
- Neu dung, cong them 1.
- Neu sai, cong them 0.
- Goi lai ham count_big voi phan danh sach con lai bills

# 3. Ham largest(bills)

Muc dich:
- Tim hoa don co gia tri lon nhat trong danh sach.
- Khong su dung ham max().

Truong hop co so:
- Neu danh sach rong, tra ve None.
- Neu danh sach chi co mot phan tu, tra ve phan tu do.

Buoc de quy:
- Lay phan tu dau tien.
- Goi lai ham largest voi phan danh sach con lai.
- So sanh phan tu dau tien voi ket qua cua lan goi de quy.
- Tra ve gia tri lon hon.

# 4. CHUOI LOI GOI DE QUY CUA total_points([45000, 120000, 59000])

Danh sach ban dau:

[45000, 120000, 59000]

Qua trinh thuc hien:

```text
total_points([45000, 120000, 59000])
= 45000 // 10000 + total_points([120000, 59000])

= 4 + 120000 // 10000 + total_points([59000])

= 4 + 12 + 59000 // 10000 + total_points([])

= 4 + 12 + 5 + 0

= 21

# 5. NEU MOT HOI VIEN CO 5.000 HOA DON THI DIEU GI XAY RA?

Neu mot hoi vien co 5.000 hoa don, cac ham de quy se phai goi lai chinh no nhieu lan.

Moi lan goi ham, danh sach se giam di mot phan tu.

Do do, do sau de quy co the len toi khoang 5.000 lan.

Tuy nhien, Python co gioi han do sau de quy mac dinh thuong khoang 1.000 lan.

Vi vay, khi xu ly danh sach co 5.000 hoa don, chuong trinh co the gap loi:

RecursionError: maximum recursion depth exceeded

# 6. KIEM THU CHUONG TRINH

Chay chuong trinh kiem tra bang lenh:

python kiem_tra.py


Cac truong hop kiem tra:

1. Danh sach rong:
   - total_points tra ve 0.
   - count_big tra ve 0.
   - largest tra ve None.

2. Danh sach co mot hoa don:
   - largest tra ve dung gia tri hoa don.

3. Hoa don duoi 10.000 dong:
   - Duoc tinh 0 diem.

4. Hoa don bang 10.000 dong:
   - Duoc tinh 1 diem.

5. Kiem tra tinh toan diem:
   - Tong diem phai chinh xac.
   - Khong lam thay doi danh sach ban dau.

6. Kiem tra dem hoa don:
   - Hoa don bang nguong van duoc tinh.
   - Hoa don nho hon nguong khong duoc tinh.

7. Kiem tra chuong trinh CLI:
   - Them hoa don hop le.
   - Nhap so tien sai.
   - Nhap nguong sai.
   - Nhap lua chon menu sai.
   - Tim hoa don lon nhat.
   - Thoat chuong trinh.