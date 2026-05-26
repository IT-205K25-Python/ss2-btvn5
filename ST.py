# (1) Thiết kế kiến trúc & Luồng dữ liệu
# Lập bảng thiết kế dữ liệu cho 5 trường thông tin (Tên biến snake_case, Câu hỏi input, Kiểu dữ liệu).
# Họ và tên bệnh nhân: patient_name, "Nhập vào tên bệnh nhân", string
# Tuổi: age, "Nhập vào tuổi bệnh nhân", int
# Nồng độ oxy trong máu - SpO2: spo2, "Nhập vào nồng độ oxy trong máu", int
# Nhịp tim - Nhịp/phút: heart_rate, "Nhập vào nhịp tim", int
# Có thẻ Bảo hiểm Y tế không? (Chỉ yêu cầu người dùng nhập chữ yes hoặc no): is_insurance, 
# "Có thẻ Bảo hiểm Y tế không? (Chỉ yêu cầu người dùng nhập chữ yes hoặc no)", string

# Thiết kế luồng chương trình (Pseudocode hoặc mô tả các bước).
# Các bước
# B1: Nhập vào các trường thông tin theo yêu cầu
# B2: Phân luồng y khoa. Báo động đỏ là spo2 < 90 or heart_rate > 120. Báo động vàng là (spo2 <= 95 and spo2 >= 90) or (heart_rate < 120 and heart_rate > 120).
# Còn lại là ở mức an toàn
# B3: Tính viện phí. Đối với trẻ dưới 6 tuổi hoặc người già trên 80 tuổi được miễn phí. Người có bảo hiểm giảm 50%. Còn lại thu 100% là 500.000
# B4: In phiếu khám bệnh

# Thiết kế các câu hỏi input() thân thiện, rõ ràng, có ví dụ để tránh người dùng nhập sai.
# "Có thẻ Bảo hiểm Y tế không? (Chỉ yêu cầu người dùng nhập chữ yes hoặc no)" là một trường hợp thiết kế input rõ
# (2) Triển khai code
# Viết source code Python hoàn chỉnh trong một file.
# Tuân thủ Clean Code: dùng snake_case, comment rõ ràng theo khối.
# In ra hai phần tách biệt: • Phiếu Khám Bệnh Điện Tử (thông tin bệnh nhân, phân luồng nổi bật, viện phí) • Log hệ thống (tên biến + kiểu dữ liệu bằng type())
patient_name = input("Nhập vào tên bệnh nhân: ")
age = int(input("Nhập vào tuổi bệnh nhân: "))
spo2 = int(input("Nhập vào nồng độ oxy trong máu: (Nhập vào số từ 0 - 100 (%))"))
heart_rate = int(input("Nhập vào nhịp tim bệnh nhân: "))
is_insurance = input("Có thẻ Bảo hiểm Y tế không? (Chỉ yêu cầu người dùng nhập chữ yes hoặc no)")
cost = 500000

if(spo2 < 90 or heart_rate > 120):
    warning = "Báo động đỏ (Cấp cứu khẩn)"
elif((spo2 <= 95 or spo2 >= 90) and (heart_rate <= 120 or heart_rate >= 100)):
    warning = "Báo động vàng (Theo dõi sát)"
else: 
    warning = "Xanh (Khám thường)"

if(age < 6 or age > 80):
    cost = 0
elif(is_insurance == "yes"):
    cost = cost * 50 / 100
else: 
    cost = cost * 1

print("--- Phiếu Khám Bệnh ---")
print(f"Tên: {patient_name}")
print(f"Tuổi: {age}")
print(f"Nồng độ oxy trong máu (spo2): {spo2}")
print(f"Nhịp tim: {heart_rate}")
print(f"Tình trạng bảo hiểm: {is_insurance}")
print(f"Mức độ khám: {warning}")
print(f"Chi phí: {cost}")

