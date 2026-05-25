raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

employees = None 

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    match int(choice):

        case 1:
            print("\n--- DỮ LIỆU GỐC ---")
            print(raw_data)

        case 2:
            print("\n--- BÁO CÁO DỮ LIỆU ---")

            employees = []
            records = raw_data.split("|")

            for record in records:
                staff = record.strip().split(";")
                if len(staff) != 4:
                    continue

                # Chuẩn hóa từng trường
                emp_id = staff[0].strip().upper()

                # Chuẩn hóa tên
                name_parts = staff[1].strip().split()
                name = " ".join(word.capitalize() for word in name_parts)

                # Chuẩn hóa SĐT
                phone = staff[2].replace("-", "").strip()
                if phone.isdigit():
                    phone = "******" + phone[-4:]
                else:
                    phone = "SĐT không hợp lệ"

                dept = staff[3].strip().upper()

                employees.append([emp_id, name, phone, dept])

            # In bảng
            print(f"{'ID':<10} {'Họ Tên':<20} {'SĐT':<15} {'Phòng Ban':<10}")
            print("-" * 60)
            for emp in employees:
                print(f"{emp[0]:<10} {emp[1]:<20} {emp[2]:<15} {emp[3]:<10}")

        case 3:
            if employees is None:
                print("Vui lòng chạy chức năng 2 trước!")
                continue

            sreach_id = input("Nhập mã nhân viên cần tìm: ").strip().upper()

            found = None
            for emp in employees:
                if emp[0] == sreach_id:
                    found = emp
                    break

            if found:
                print("\n--- KẾT QUẢ TÌM KIẾM ---")
                print(f"ID: {found[0]}")
                print(f"Họ tên: {found[1]}")
                print(f"SĐT: {found[2]}")
                print(f"Phòng ban: {found[3]}")
            else:
                print("Không tìm thấy nhân viên")

        case 4:
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
