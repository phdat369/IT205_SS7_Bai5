# Phân tích 
# Đầu tiên đề bài cho ta 1 biến trong đó có các sản phẩm ngăn các bởi dấu ";"
# Trong các sản phẩm đó thì thông tin của từng sản phẩm cách nhau bởi dấu "-"
# Trước hết thì ta có 4 chức năng vì thế chúng ta cần tạo 1 menu gồm 4 chức năng 
# Menu này hoạt động dựa trên vòng while và break thoát khỏi chương trình khi người dùng nhập chức năng là 4
# Ở chức năng đầu tiên thì chúng ta cần in ra dữ liệu gốc ban đầu thì chúng ta chỉ cần print ra biến lưu mảng gốc ban đầu 
# Còn ở chức năng thứ 2 thì để bài yêu cầu là in ra báo cáo vì thế ta cần tách các thông tin của sản phẩm ra
# Sau đó lần lượt xóa khoảng trắng, chuyển chữ hoa thành chữ thường, chuyển năm từ có 2 chữ số thành 4 chữ số và sau đó in ra báo cáo theo định dạng đúng 
# Ở chức thứ 3 là tra cứu theo serial thì ta yêu cầu người dùng nhập vào 2 số từ đó đối chiếu với 2 số cuối serial của từng sản phẩm 
# Nếu có thì in ra thông tin sản phẩm đó còn nếu không thì in ra là không tìm thấy sản phẩm phù hợp 
# Còn chức năng cuối cùng là break ra khỏi vòng lặp và kết thúc chương trình 

# Viết code 

raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 " 
while True:
    choose = int(input("""===== HE THONG GIAI MÃ DU LIEU KHO HÀNG =====
1. Hiện thị chuỗi mã vạch gốc
2. Giải mã, làm sạch và in ra báo cáo kiếm kê
3. Tra cứu nhanh theo đuôi Serial
4. Thoát chương trình
Nhập lựa chọn của bạn (1-4): """))
    match choose:
        case 1:
            print(raw_batch)
        case 2: 
            products = raw_batch.strip().split(" ; ")
            print()
            print(f"{"MÃ SP": <10} | {"XUẤT XỨ": <10} | {"NĂM SX": <10} | {"SERIAL": <10} | {"TRẠNG THÁI": <20}")
            count = 0
            for product in products:
                info_product = product.strip().split("-")
                id_product = info_product[0].upper()
                origin_product = info_product[1].upper()
                year_out = "20" + info_product[2]
                serial_product = info_product[3]
                if serial_product.isdigit():
                    status = "PASS"
                    count += 1
                else: 
                    status = "REJECT"
                print(f"{id_product: <10} | {origin_product: <10} | {year_out: <10} | {serial_product: <10} | {status: <20}")
            print()
            print(f"Đã giải mã thành công {count} sản phẩm hợp lệ / Tổng số {len(products)}")
            print()
        case 3:
            search_product = input("Nhập 2 số serial cuối của sản phẩm mà bạn muốn tìm kiếm: ")
            products = raw_batch.strip().split(" ; ")
            count = 0
            for product in products:
                info_product = product.strip().split("-")
                id_product = info_product[0].upper()
                origin_product = info_product[1].upper()
                year_out = "20" + info_product[2]
                serial_product = info_product[3]
                if serial_product.isdigit():
                    status = "PASS"
                else: 
                    status = "REJECT"
                if search_product in serial_product[1:]:
                    print()
                    print(f"{"MÃ SP": <10} | {"XUẤT XỨ": <10} | {"NĂM SX": <10} | {"SERIAL": <10} | {"TRẠNG THÁI": <20}")
                    print(f"{id_product: <10} | {origin_product: <10} | {year_out: <10} | {serial_product: <10} | {status: <20}")
                    print()
                    count += 1
            if count == 0:
                print("Không tìm thấy sản phẩm")
        case 4:
            print("Đóng ca kiểm kho. Chào tạm biệt")
            break
        case _:
            print("Lựa chọn không hợp lệ")