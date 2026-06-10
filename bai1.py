# Danh sách chẩn đoán hiện tại của bệnh nhân Nguyễn Văn A
# patient_diagnoses = ["Sốt Xuất Huyết"]
# # Hàm chuẩn hóa tên bệnh và thêm vào hồ sơ
# def add_diagnosis(raw_diagnosis, current_list):
# # Cố gắng chuẩn hóa tên bệnh
# raw_diagnosis.strip()
# raw_diagnosis.title()
# # Thêm chẩn đoán vào danh sách bệnh án
# current_list.extend(raw_diagnosis)
# return current_list
# # Bác sĩ nhập thêm một chẩn đoán mới bị lỗi định dạng
# new_diagnosis = "   viEm phE QUan   "
# # Gọi hàm để xử lý và cập nhật hồ sơ
# updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)
# print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)
'''
Tại sao hai dòng lệnh raw_diagnosis.strip() và raw_diagnosis.title() trong hàm không hề làm thay đổi giá trị của biến raw_diagnosis?
vì string trong python là kiểu dữ liệu bất biến (immutable), các phương thức xử lý không thể sửa đổi trực tiếp chuỗi gốc mà chỉ tạo ra một chuỗi mới

Để các hàm xử lý chuỗi ở trên thực sự phát huy tác dụng và chuỗi mới được lưu lại, ta cần sửa lại cú pháp gán biến như thế nào?
cần gán ngược lại kết quả vào biến: raw_diagnosis = raw_diagnosis.strip().title()

Phương thức extend() của List hoạt động như thế nào khi tham số truyền vào là một chuỗi văn bản (String)? Tại sao kết quả in ra lại xuất hiện các ký tự 'v', 'i', 'E', 'm' nằm rời rạc?
khi truyền vào một chuỗi, hàm extend() sẽ coi chuỗi đó là một iterable và lặp qua từng ký tự để thêm riêng lẻ từng ký tự đó vào cuối list

Để khắc phục lỗi "vỡ vụn" chữ cái và đưa nguyên vẹn một chuỗi vào danh sách, ta cần thay thế extend() bằng phương thức nào của List?
thay thế bằng phương thức append()
'''

patient_diagnoses = ["Sốt Xuất Huyết"]

def add_diagnosis(raw_diagnosis, current_list):
    normalized_diagnosis = raw_diagnosis.strip().title()
    current_list.append(normalized_diagnosis)
    return current_list

new_diagnosis = "   viEm phE QUan   "
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)

print("hồ sơ bệnh án (các chẩn đoán):", updated_diagnoses)