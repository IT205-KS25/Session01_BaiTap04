#------------------------------------------------------- 
# Giải pháp 1: Ép kiểu ngay khi nhập dữ liệu
# patient_id = input("Nhập mã bệnh nhân: ")
# temperature = float(input("Nhập nhiệt độ: "))
# heart_rate = int(input("Nhập nhịp tim: "))

# ------------------------------------------------------
# Giải pháp 2: Lưu tạm dạng String rồi mới ép kiểu
# patient_id = input("Nhập mã bệnh nhân: ")
# temp_str = input("Nhập nhiệt độ: ")
# heart_str = input("Nhập nhịp tim: ")

# temperature = float(temp_str)
# heart_rate = int(heart_str)


# ------------------------------------------------------
# Bảng so sánh hai giải pháp
# Tiêu chí	                    Giải pháp 1	                  Giải pháp 2
# Số lượng biến cần dùng	       Ít hơn	                    Nhiều hơn
# Độ ngắn gọn của code	           Ngắn gọn	                    Dài hơn
# Khả năng dễ debug	               Khó kiểm tra dữ liệu gốc	    Dễ kiểm tra lỗi


# Giải pháp 2:
patient_id = input("Nhập vào mã bệnh nhân: ")
patient_temperature_String = input("Nhập vào nhiệt độ cơ thể của bệnh nhân: ")
patient_heart_rate_String = input("Nhập vào nhịp tim của bệnh nhân: ")

patient_temperature=float(patient_temperature_String)
patient_heart_rate=int(patient_heart_rate_String)

print("---- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ----")
print(f"Mã bệnh nhân: {patient_id}")
print(f"Nhiệt độ cơ thể: {patient_temperature} độ C")
print(f"--> Kiểu dữ liệu hệ thống ghi nhận: {type(patient_temperature)}")
print(f"Nhịp tim: {patient_heart_rate} nhịp/phút")
print(f"--> Kiểu dữ liệu hệ thống ghi nhận: {type(patient_heart_rate)}")
print("-----------------------------------")
