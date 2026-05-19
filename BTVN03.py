name = input("Nhập họ tên bệnh nhân: ").strip()
age = int(input("Nhập tuổi bệnh nhân: "))

if name == "" or age < 0 or age > 150:
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
else:
    if age < 6:
        result = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
    elif age >= 80:
        result = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
    else:
        result = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

    print("\n===== PHIẾU KHÁM BỆNH ĐIỆN TỬ =====")
    print("Họ tên:", name)
    print("Tuổi:", age)
    print("Kết quả phân luồng:", result)