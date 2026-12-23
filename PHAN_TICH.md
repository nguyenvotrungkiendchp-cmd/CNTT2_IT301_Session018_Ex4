# phan tich va thiet ke vietjet boarding cli

## 1 input va output cua tung chuc nang

### chuc nang 1 xem thu tu len may bay

- input: khong can nhap them du lieu
- xu ly: tao ban sao danh sach khach va sap xep theo ba tieu chi
- output: in danh sach theo thu tu moi len may bay
- neu danh sach rong thi in khong con khach cho
- viec xem danh sach khong lam thay doi danh sach check-in ban dau

### chuc nang 2 check-in hanh khach

- input: ma ve nhom va ghe
- ma ve duoc bo khoang trang va chuyen thanh chu hoa
- ma ve hop le co dang vj va 4 chu so
- nhom duoc so sanh khong phan biet hoa thuong va luu theo ten chuan
- ghe duoc bo khoang trang va chuyen thanh chu hoa
- ghe gom hang tu 1 den 40 va chu tu a den f
- neu ma ve da ton tai thi bao hanh khach da check-in
- neu ghe da co nguoi thi bao ghe da co nguoi
- neu hop le thi them khach vao danh sach va thong bao da check-in

### chuc nang 3 moi k khach

- input: k duoi dang chuoi
- neu k khong phai so nguyen hoac nho hon 1 hoac lon hon so khach dang cho thi bao loi
- neu hop le thi sap xep ban sao roi lay k khach dau tien
- xoa cac khach duoc moi khoi danh sach cho
- output: in ma ve theo dung thu tu moi len may bay
- neu moi het khach thi danh sach cho tro thanh rong

### chuc nang 4 thoat

- input: lua chon 4
- output: thong bao so khach con lai va ket thuc chuong trinh

## 2 luong chuong trinh

1. tao danh sach khach mau bang make_passengers
2. hien thi menu
3. nhan lua chon cua nguoi dung
4. neu chon 1 thi sap xep ban sao va hien thi
5. neu chon 2 thi nhan ma ve nhom ghe va goi check_in
6. neu chon 3 thi nhan k va goi board
7. neu chon 4 thi thong bao so khach con lai va thoat
8. neu lua chon khac thi in loi va quay lai menu
9. moi loi du lieu deu duoc bat va in sau chu loi de chuong trinh tiep tuc

## 3 thiet ke khoa so sanh ba tieu chi

thu tu uu tien duoc xac dinh bang bo ba gia tri

- khoa thu nhat la hang uu tien cua nhom: ho tro dac biet la 0 skyboss la 1 thuong la 2 va so nho hon dung truoc
- khoa thu hai la so hang ghe nhung doi dau thanh so am de hang lon hon dung truoc
- khoa thu ba la chu ghe a den f va chu nho hon dung truoc

vi du ghe 31a co khoa hang ghe la -31 va ghe 31f la -31 nhung a nho hon f nen 31a dung truoc 31f

khoa day du co dang (hang_nhom, -so_hang, chu_ghe)

so sanh tuple theo thu tu tu trai sang phai se tu dong uu tien nhom truoc sau do den hang ghe giam dan va cuoi cung la chu ghe tang dan

## 4 giai thuat insertion sort

1. tao ban sao tung dong cua danh sach khach de khong sua danh sach goc
2. bat dau tu khach thu hai vi khach dau tien duoc xem la da dung vi tri
3. lay khach hien tai lam khach can chen va tao khoa so sanh
4. so sanh khoa cua khach can chen voi khach ben trai
5. neu khach ben trai co khoa lon hon thi dich khach ben trai sang phai
6. lap lai den khi gap khach co khoa nho hon hoac bang hoac da den dau danh sach
7. chen khach hien tai vao o trong vua tao ra
8. tiep tuc den het danh sach

do phuc tap thoi gian truong hop tot nhat la o(n) khi danh sach da gan dung thu tu
truong hop xau nhat la o(n^2) khi danh sach nguoc thu tu
bo nho phu la o(n) do can tao ban sao

## 5 luu do insertion sort

\`\`\`text
bat dau
   |
   v
tao ban sao danh sach
   |
   v
chon khach thu hai
   |
   v
con khach de xet khong
   | khong
   v
ket thuc
   ^
   |
lay khach hien tai va khoa so sanh
   |
   v
so sanh voi khach ben trai
   |
   v
khoa ben trai lon hon khong
   | co                 | khong
   v                    v
dich sang phai       chen khach hien tai
   |                    |
   +---- so sanh tiep --+
\`\`\`

## 6 chay tay tren 6 khach mau

danh sach ban dau theo thu tu check-in

1. vj1001 thuong 12c
2. vj1002 skyboss 2a
3. vj1003 thuong 31f
4. vj1004 ho tro dac biet 18b
5. vj1005 thuong 31a
6. vj1006 skyboss 1c

bat dau voi khach dau tien vj1001

- chen vj1002: skyboss co uu tien cao hon thuong nen dung truoc vj1001
- chen vj1003: nhom thuong cung nhom voi vj1001 nhung hang 31 lon hon 12 nen dung truoc
- chen vj1004: ho tro dac biet co uu tien cao nhat nen dung dau
- chen vj1005: cung nhom thuong voi vj1003 va cung hang 31 nhung ghe a nho hon f nen dung truoc
- chen vj1006: cung nhom skyboss voi vj1002 nhung hang 1 nho hon hang 2 nen vj1002 dung truoc

ket qua cuoi cung

1. vj1004 ho tro dac biet 18b
2. vj1002 skyboss 2a
3. vj1006 skyboss 1c
4. vj1005 thuong 31a
5. vj1003 thuong 31f
6. vj1001 thuong 12c

## 7 xu ly cac truong hop bien

- ma ve viet thuong duoc chuyen thanh chu hoa truoc khi luu
- nhom viet thuong van duoc chap nhan va luu ten chuan
- ghe viet thuong duoc chuyen thanh chu hoa
- ma ve sai dinh dang bi tu choi
- ma ve trung bi tu choi
- nhom khong nam trong ba nhom hop le bi tu choi
- ghe ngoai khoang 1 den 40 hoac chu ngoai a den f bi tu choi
- ghe da co nguoi bi tu choi
- k bang 0 lon hon so khach hoac khong phai so nguyen bi tu choi
- danh sach rong khi xem thi thong bao khong con khach cho
- xem thu tu chi thao tac tren ban sao nen khong thay doi danh sach goc
- khong su dung sort hoac sorted ma tu cai dat insertion sort
