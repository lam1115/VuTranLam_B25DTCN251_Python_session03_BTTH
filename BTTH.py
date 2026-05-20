print("Thông tin nhân viên: ")
number_of_employees = ""
while True:
    number_of_employees = int(input("Nhâp số lượng nhân viên: "))
    if number_of_employees <= 0:
        print("LỖI: Số lượng nhân viên phải lớn hơn 0")
    else:
        for i in range(number_of_employees):
            employee_name = ""
            while True:
                employee_name = input("Nhập tên nhân viên: ")
                if employee_name.strip() == "":
                    print("LỖI: Tên nhân viên không để trống")
                else:
                    break

            number_of_working_days = ""
            while True:
                number_of_working_days = int(input("Nhập số ngày đi làm: "))
                if number_of_working_days <= 0:
                    print("LỖI: Số ngày đi làm phải lớn hơn 0")
                else:
                    break

            print(f"Tên: {employee_name}")
            print(f"Số ngày đi làm: {number_of_employees}")
            if number_of_working_days < 20:
                print("Cần cải thiện chuyên cần")
            else:
                print("Nhân viên chuyên cần tốt")

    ans = ""
    while True:
        ans = input("Tiếp tục chương trình? (y/n): ")
        if ans.strip() == "":
            print("LỖI: Không để trống")
        else:
            break

    if ans == "n" or ans == "N":
        break
