# Giải pháp:
# 1. Lồng ghép cấu trúc vòng lặp 'for' 2 tầng để duyệt Chi nhánh và Lớp học.
# 2. Sử dụng 'while True' để xây dựng bộ lọc chặn bẫy dữ liệu số âm 
# 3. Phân luồng đánh giá 'if-elif-else' chuẩn xác biên bao gồm bẫy vắng 100% 

total_branches = int(input("Nhập số lượng chi nhánh: "))
for i in range(1, total_branches + 1):
    print(f"Chi nhánh {i}:")
    for j in range(1, 3):
        while True:
            attendance_count = int(input(f"Nhập số học viên đi học của lớp {j}: "))
            
            if attendance_count < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
            else:
                break
        if attendance_count == 0:
            print(f"Chi nhánh {i} - Lớp {j}: Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.\n")
        elif attendance_count >= 20:
            print(f"Chi nhánh {i} - Lớp {j}: Lớp học ổn định\n")
        else:
            print(f"Chi nhánh {i} - Lớp {j}: Lớp cần được nhắc nhở theo dõi\n")
    