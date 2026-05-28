# Phân tích:
# Bảng thiết kế dữ liệu
# Tên biến (snake_case)	Kiểu dữ liệu	Câu hỏi input() mẫu	                    Điều kiện Validation (Hợp lệ)
# employee_id	                str	       Enter Employee ID (e.g., DEV01):	                    Not null
# employee_name	            str	        Enter Full Name:	                                Not null
# current_salary              float       Enter current Salary in VND            Phải là số và giá trị phải > 0.
#                                             (Number > 0): 
# performance_score           float       Enter Performance Score                Phải là số và nằm trong đoạn [1.0, 5.0].
#                                             (1.0 to 5.0):
# experience_years            int         Enter Year of Experience               Phải là số nguyên và giá trị phải >= 0
#                                             (Integer >= 0):

# Pseudocode
# BẮT ĐẦU
#     IN "=== KIOSK HR: CẬP NHẬT HỒ SƠ & ĐÁNH GIÁ KPI ==="
    
#     VÒNG LẶP VÔ HẠN (Vòng lặp ngoài - Duyệt nhiều nhân viên):
#         VÒNG LẶP TRUE:
#             NHẬP employee_id
#             NẾU employee_id hợp lệ THÌ BREAK, NGƯỢC LẠI BÁO LỖI
            
#         VÒNG LẶP TRUE:
#             NHẬP employee_name
#             NẾU employee_name hợp lệ THÌ BREAK, NGƯỢC LẠI BÁO LỖI
            
#         VÒNG LẶP TRUE:
#             NHẬP current_salary (ép kiểu float)
#             NẾU current_salary > 0 THÌ BREAK, NGƯỢC LẠI BÁO LỖI
            
#         VÒNG LẶP TRUE:
#             NHẬP performance_score (ép kiểu float)
#             NẾU 1.0 <= performance_score <= 5.0 THÌ BREAK, NGƯỢC LẠI BÁO LỖI
            
#         VÒNG LẶP TRUE:
#             NHẬP experience_years (ép kiểu int)
#             NẾU experience_years >= 0 THÌ BREAK, NGƯỢC LẠI BÁO LỖI
            
#         IN "E-PROFILE CẬP NHẬT" (Định dạng khung viền chỉn chu)
#         IN "IT SYSTEM LOG" (Tên biến + kiểu dữ liệu thực tế bằng type())
        
#         NHẬP choice ("Do you want to enter another employee? (y/n): ")
#         NẾU choice.lower() == 'n' THÌ:
#             IN "Đang tắt Kiosk... Tạm biệt!"
#             BREAK (Thoát vòng lặp ngoài và kết thúc)
# KẾT THÚC

#Phần code:
print("     KIOSK HR: CẬP NHẬT HỒ SƠ & ĐÁNH GIÁ KPI")
while True:
    print("[Nhập thông tin nhân viên]")
    while True:
        employee_id = input("1. Enter Employee ID (e.g., DEV01): ").strip()
        if not employee_id:
            print("[!] LỖI: Mã nhân viên không được để trống. Vui lòng nhập lại!")
        else:
            break
    while True:
        employee_name = input("2. Enter Full Name: ").strip()
        if not employee_name:
            print("[!] LỖI: Họ và tên không được để trống. Vui lòng nhập lại!")
        else:
            break
    while True:
        try:
            current_salary = float(input("3. Enter current Salary in VND (Number > 0): "))
            if current_salary <= 0:
                print("[!] LỖI: Lương không thể là số âm hoặc bằng 0. Vui lòng nhập lại!")
            else:
                break
        except ValueError:
            print("[!] LỖI: Sai định dạng số. Vui lòng nhập một số hợp lệ!")
    while True:
        try:
            performance_score = float(input("4. Enter Performance Score (1.0 to 5.0): "))
            if not (1.0 <= performance_score <= 5.0):
                print("[!] LỖI: Điểm KPI phải nằm trong khoảng từ 1.0 đến 5.0!")
            else:
                break
        except ValueError:
            print("[!] LỖI: Sai định dạng số thập phân. Vui lòng nhập lại!")
    while True:
        try:
            experience_years = int(input("5. Enter Year of Experience (Integer >= 0): "))
            if experience_years < 0:
                print("[!] LỖI: Số năm kinh nghiệm không được nhỏ hơn 0!")
            else:
                break
        except ValueError:
            print("[!] LỖI: Vui lòng nhập một số nguyên hợp lệ!")
    print("\n==========================================================")
    print(f"{'E-PROFILE CẬP NHẬT':^58}")
    print("==========================================================")
    print(f"- ID: {employee_id}")
    print(f"- Name: {employee_name}")
    print(f"- Salary: {current_salary:,.1f} VND")  # Định dạng hiển thị dấu phẩy phân tách nghìn
    print(f"- KPI Score: {performance_score:.1f} / 5.0")
    print(f"- Experience: {experience_years} years")
    print("==========================================================")
    print(f"{'IT SYSTEM LOG':^58}")
    print("==========================================================")
    print(f"{'employee_id':<20} | {str(type(employee_id))}")
    print(f"{'employee_name':<20} | {str(type(employee_name))}")
    print(f"{'current_salary':<20} | {str(type(current_salary))}")
    print(f"{'performance_score':<20} | {str(type(performance_score))}")
    print(f"{'experience_years':<20} | {str(type(experience_years))}")
    print("----------------------------------------------------------\n")
    user_choice = input("Do you want to enter another employee? (y/n): ").strip().lower()
    print()
    if user_choice == 'n':
        print("Đang tắt Kiosk... Tạm biệt!")
        break