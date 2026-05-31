transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

# transaction.strip() không thay đổi trực tiếp chuỗi gốc
# vì string trong Python là immutable (bất biến)

# Chuỗi giao dịch thực tế được phân tách bằng dấu |

# transaction.split("-") là sai
# vì dấu - chỉ nằm trong mã khóa học PYTHON-01
# không phải ký tự phân tách dữ liệu chính

# Khi split("-"), dữ liệu sẽ bị lệch
# ví dụ:
# ['  nguyEN vAn a | PYTHON', '01 | 15000000 | paid  ']

# Sau khi split("|"), mỗi phần vẫn còn khoảng trắng
# nên cần strip() từng phần riêng biệt

# amount ban đầu là chuỗi
# cần chuyển sang int trước khi format tiền
# để dùng được dấu phẩy phân cách hàng nghìn

transaction = transaction.strip()

parts = transaction.split("|")

student_name = parts[0].strip().title()

course_code = parts[1].strip()

amount = int(parts[2].strip())

status = parts[3].strip().upper()

formatted_amount = f"{amount:,} VND"

print("===== BÁO CÁO GIAO DỊCH =====")

print(f"Học viên: {student_name}")
print(f"Khóa học: {course_code}")
print(f"Số tiền: {formatted_amount}")
print(f"Trạng thái: {status}")