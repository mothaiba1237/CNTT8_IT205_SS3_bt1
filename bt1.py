# 1. PHÂN TÍCH LỖI
# total_budget được đặt trong vòng lặp
# nên mỗi lần lặp biến sẽ bị reset về 0.
# Vì vậy chương trình không cộng dồn được
# mà chỉ giữ lương của người cuối cùng.

# 2. SỬA LỖI

print("=== PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ===")

total_budget = 0

for employee_number in range(1, 4):
    print("Đang xử lý nhân viên số", employee_number)
    salary = int(input("  Nhập mức lương (VNĐ): "))
    total_budget = total_budget + salary

print("→ KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VND")