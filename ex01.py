'''
1. Tại sao hai dòng lệnh raw_diagnosis.strip() và raw_diagnosis.title() trong hàm 
không hề làm thay đổi giá trị của biến raw_diagnosis?(Gợi ý: giải thích về tính 
chất của String trong Python).
--> Trong python, string là immutable các hàm xử lý chuỗi sẽ không thể lm thay đổi chuỗi gốc,
nên khi chuẩn hóa phải gán lại giá trị mới cho chuỗi, trong đoạn code này thì 
biến raw_diagnosis chỉ được xử lý mà chưa gán lại giá trị mới
2. Để các hàm xử lý chuỗi ở trên thực sự phát huy tác dụng và chuỗi mới được lưu lại, 
ta cần sửa lại cú pháp gán biến như thế nào?
--> gán lại raw_diagnosis.strip().title() cho chính raw_diagnosis
3. Phương thức extend() của List hoạt động như thế nào khi tham số truyền vào là một chuỗi văn bản (String)? 
Tại sao kết quả in ra lại xuất hiện các ký tự 'v', 'i', 'E', 'm' nằm rời rạc?
--> extend() duyệt qua từng phần tử của iterable và thêm từng phần tử đó vào cuối danh sách.
đó là nguyên nhân tại sao kết quả lại in ra các ký tự rời rạc thay vì cụm ký tự như mong muốn
4. Để khắc phục lỗi "vỡ vụn" chữ cái và đưa nguyên vẹn một chuỗi (ví dụ: "Viem Phe Quan") vào danh sách, 
ta cần thay thế extend() bằng phương thức nào của List?
->> thay thế extend bằng append
'''




# Danh sách chẩn đoán hiện tại của bệnh nhân Nguyễn Văn A
patient_diagnoses = ["Sốt Xuất Huyết"]
# Hàm chuẩn hóa tên bệnh và thêm vào hồ sơ
def add_diagnosis(raw_diagnosis, current_list):
    # Cố gắng chuẩn hóa tên bệnh
    raw_diagnosis = raw_diagnosis.strip().title()
    # Thêm chẩn đoán vào danh sách bệnh án
    current_list.append(raw_diagnosis)
    return current_list

# Bác sĩ nhập thêm một chẩn đoán mới bị lỗi định dạng
new_diagnosis = "  viEm phE QUan  "

# Gọi hàm để xử lý và cập nhật hồ sơ
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)