""" 
    Input: Số lượng phiếu đăng ký: kiểu int , Chuỗi đăng ký: kiểu str
    Output: Sau khi chuẩn hóa như đề bài

    Đề xuất giải pháp : dùng các phương thức xử lý chuỗi sử dụng

    Các bước xử lý 
    + B1: Nhập số lượng phiếu đăng ký
    + B2: Kiểm tra số lượng hợp lệ
    + B3: Nhập từng chuỗi đăng ký
    + B4: Tách dữ liệu bằng dấu |
    + B5: Kiểm tra đủ 4 phần dữ liệu
    + B6: Chuẩn hóa
    + B7: Kiểm tra email có chứa @
    + B8: Kiểm tra độ dài mã học viên
    + B9: Tạo mã xác nhận
    + B10: In kết quả
 """

ticket_count = int(input("Nhập số lượng phiếu đăng ký: "))

if ticket_count <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
else:
    for i in range(ticket_count):
        register = input("\nNhập thông tin đăng ký: ")
        parts = register.split("|")

        if len(parts) != 4:

            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue
        
        student_name = parts[0].strip().title()
        course_name = parts[1].strip().title()
        student_code = parts[2].strip().upper()
        email = parts[3].strip().lower()

        if "@" not in email:

            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue

        if len(student_code) < 5:

            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue

        confirm_code = student_code + "_" + course_name.upper().replace(" ", "-")

        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print("Học viên:", student_name)
        print("Khóa học:", course_name)
        print("Mã học viên:", student_code)
        print("Email:", email)
        print("Mã xác nhận:", confirm_code)