print("===== HỆ THỐNG TIẾP NHẬN BỆNH ÁN =====")

# Nhập thông tin bệnh nhân
patient_name = input("Nhập họ tên bệnh nhân: ")
medical_id = input("Nhập mã bệnh án: ")
department = input("Nhập khoa/phòng khám: ")

# Hiển thị phiếu khám điện tử
print("\n===== PHIẾU KHÁM BỆNH ĐIỆN TỬ =====")

print(
    "Bệnh nhân:",
    patient_name,
    "- Mã BA:",
    medical_id,
    "- Chuyển tới:",
    department
)

print("===== TIẾP NHẬN THÀNH CÔNG =====")