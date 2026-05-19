# A. BẢNG THIẾT KẾ DỮ LIỆU (DATA DESIGN TABLE)
# ------------------------------------------------------------------------------
# | Tên biến          | Câu hỏi input() thân thiện, rõ ràng       | Kiểu dữ liệu | Điều kiện validation (Ràng buộc dữ liệu)       |
# |-------------------|-------------------------------------------|--------------|------------------------------------------------|
# | id_staff          | "Nhập id nhân viên: "                     | string       | Không bắt buộc bẫy lỗi số (Nhận cả chữ và số)  |
# | name_staff        | "Nhập tên nhân viên: "                    | string       | Không bắt buộc bẫy lỗi số                      |
# | salary_staff      | "Nhập lương của nhân viên: "              | float        | Phải là số thực, có giá trị > 0                |
# | score_kpi         | "Nhập KPI của nhân viên (1.0 to 5.0): "   | float        | Phải là số thực, nằm trong đoạn [1.0, 5.0]     |
# | experience_time   | "Số năm kinh nghiệm của nhân viên: "       | int          | Phải là số nguyên, có giá trị >= 0             |
# ------------------------------------------------------------------------------
# => Đánh giá tiêu chí: Đạt yêu cầu gồm 5 trường thông tin (2 chuỗi, 3 số/thập phân)

# ------------------------------------------------------------------------------
# B. PHÁC THẢO LUỒNG CHƯƠNG TRÌNH (PSEUDOCODE)
# ------------------------------------------------------------------------------
# BẮT ĐẦU VÒNG LẶP VÔ HẠN (while True)
#   │
#   ├──> BƯỚC 1: LỜI CHÀO & TIÊU ĐỀ HỆ THỐNG
#   │    └── Hiển thị giao diện "KIOSK HR : CẬP NHẬT HỒ SƠ & ĐÁNH GIÁ KPI"
#   │
#   ├──> BƯỚC 2: NHẬP DỮ LIỆU (CÓ THIẾT LẬP VALIDATION)
#   │    ├── Nhập 'id_staff' và 'name_staff' (Dạng chuỗi)
#   │    ├── VÒNG LẶP VALIDATION LƯƠNG:
#   │    │    └── Ép kiểu sang float. Nếu lỗi ValueError hoặc <= 0 -> Yêu cầu nhập lại.
#   │    ├── VÒNG LẶP VALIDATION KPI:
#   │    │    └── Ép kiểu sang float. Nếu lỗi ValueError hoặc ngoài khoảng 1.0-5.0 -> Nhập lại.
#   │    └── VÒNG LẶP VALIDATION KINH NGHIỆM:
#   │         └── Ép kiểu sang int. Nếu lỗi ValueError hoặc < 0 -> Yêu cầu nhập lại.
#   │
#   ├──> BƯỚC 3: IN KẾT QUẢ XỬ LÝ (OUTPUT)
#   │    ├── Hiển thị bảng "E-PROFILE CẬP NHẬT" với đầy đủ thông tin vừa nhập.
#   │    └── Hiển thị bảng "IT SYSTEM LOG" kiểm tra kiểu dữ liệu thực tế (type).
#   │
#   └──> BƯỚC 4: HỎI TIẾP TỤC HAY KHÔNG (Y/N)
#        ├── VÒNG LẶP VALIDATION LỰA CHỌN:
#        │    ├── Nếu user nhập 'y' -> Trả về True -> `continue` (Quay lại Bước 1)
#        │    ├── Nếu user nhập 'n' -> Trả về False -> `break` (Dừng chương trình)
#        │    └── Nếu nhập ký tự khác -> Báo lỗi, yêu cầu nhập lại đúng 'y' hoặc 'n'.
#        │
# KẾT THÚC CHƯƠNG TRÌNH (Hiển thị "Đang tắt Kiosk... Tạm biệt!")

import sys

while True:
    print("====================================================")
    print("      KIOSK HR : CẬP NHẬT HỒ SƠ & ĐÁNH GIÁ KPI      ")
    print("====================================================")
    print("[Nhập thông tin sinh viên]")
    id_staff = input("Nhập id nhân viên: ")
    name_staff = input("Nhập tên nhân viên: ")

    #Vòng lặp lương
    is_active = True
    while is_active:
        try:
            salary_staff = float(input("Nhập lương của nhân viên: "))
            if salary_staff > 0:
                break
            print("[!] LỖI: Lương không thể là số âm hoặc bằng 0. Vui lòng nhập lại!")
        except ValueError:
            print("[LỖI] Vui lòng nhập một số hợp lệ.")

    #KPI
    while is_active:
        try:
            score_kpi = float(input("Nhập KPI của nhân viên (1.0 to 5.0): "))
            if score_kpi >= 1 and score_kpi <= 5:
                break
            print("[!] LỖI: Điểm KPI phải nằm trong khoảng tuwg 1.0 - 5.0.!")
        except ValueError:
            print("[LỖI] Vui lòng nhập một số hợp lệ.")

    try:
        experience_time = int(input("Số năm kinh nghiệm của nhân viên: "))
        if experience_time < 0:
            print("Số năm kinh nghiệm không được âm!")
    except ValueError:
        print("Vui lòng nhập đúng kiểu dữ liệu!")

    print("========================================================")
    print("                   E-PROFILE CẬP NHẬT                   ")
    print("========================================================")
    print(f"ID: {id_staff}")
    print(f"Name: {name_staff}")
    print(f"Salary: {salary_staff} VNĐ")
    print(f"KPI Score: {score_kpi} / 5.0")
    print(f"Experience: {experience_time} years")
    print("========================================================")
    print("                     IT SYSTEM LOG                      ")
    print("========================================================")
    print(f"{'employee_id':<25} | ", type(id_staff))
    print(f"{'employee_name':<25} | ", type(name_staff))
    print(f"{'employee_salary':<25} | ", type(salary_staff))
    print(f"{'performace_score':<25} | ", type(score_kpi))
    print(f"{'experience_years':<25} | ", type(experience_time))
    print("--------------------------------------------------------")
    while is_active:
        user_input = input("Do you want to enter another employee? (y/n): ")
        
        if user_input == "y":
            is_confirm = True
            break 
        # Thoát vòng lặp hỏi y/n
        elif user_input == "n":
            is_confirm = False
            break
        # Thoát vòng lặp hỏi y/n
        else:
            print("Vui lòng nhập y hoặc n")

    if is_confirm:
        continue
    else:
        print("Đang tắt Kiosk... Tạm biệt!")
        break




