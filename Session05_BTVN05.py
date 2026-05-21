while True:
    print("\n===== MENU =====")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Xem hướng dẫn sử dụng")
    print("3. Thoát chương trình")

    choice = int(input("Nhập lựa chọn: "))
    if choice < 1 or choice > 3:
        print("Lựa chọn không hợp lệ!")
        continue

    if choice == 1:
        branch_qty = int(input("\nNhập số lượng chi nhánh: "))
        total_students = 0
        highest_branch = 0
        flag = 0
        class_list = ""
        
        for i in range(branch_qty):
            print(f"\nChi nhánh {i + 1}")
            class_qty = int(input("Nhập số lớp học: "))
            student_branch = 0
            for j in range(class_qty):
                student_qty = int(input(f"Nhập số học viên lớp {j + 1}: "))
                while student_qty < 0:
                    print("Số học viên không hợp lệ!")
                    student_qty = int(input(f"Nhập số học viên lớp {j + 1}: "))
                    
                student_branch += student_qty
                if student_qty < 10:
                    flag = 1
                    class_list += (f"Chi nhánh {i + 1} - Lớp {j + 1}: {student_qty} học viên\n")
        
            print(f"Tổng học viên chi nhánh {i + 1}: {student_branch}")
            if student_branch > total_students:
                total_students = student_branch
                highest_branch = i + 1

        print(f"\nChi nhánh có số học viên cao nhất: Chi nhánh {highest_branch}")
        print("\n--- DANH SÁCH LỚP CÓ DƯỚI 10 HỌC VIÊN ---")
        if flag == 0:
            print("Không có lớp nào có dưới 10 học viên!")
        else:
            print(class_list)
    elif choice == 2:
        print("\n--- HƯỚNG DẪN SỬ DỤNG ---")
        print("- Chọn chức năng từ menu")
        print("- Nhập số lượng chi nhánh")
        print("- Nhập số lớp học")
        print("- Nhập số học viên từng lớp")
        print("- Số học viên không được âm")
        print("- Hệ thống thống kê và hiển thị kết quả")
    elif choice == 3:
        print("Thoát chương trình!")
        break

