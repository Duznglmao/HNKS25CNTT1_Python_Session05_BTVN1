"""
Vì sao báo cáo không gom dữ liệu theo từng chi nhánh?
Vì vòng lặp tháng nằm ngoài nên chương trình sẽ duyệt từng tháng rồi mới duyệt qua chi nhánh. 
Kết quả là dữ liệu bị hiển thị theo tháng chứ không tụ lại theo từng chi nhánh.

Vòng lặp ngoài nên duyệt theo chi nhánh hay theo tháng?
Nên duyệt theo chi nhánh

Vòng lặp trong nên duyệt theo chi nhánh hay theo tháng?
Nên duyệt theo tháng
"""

branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        revenue = int(input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: "))
        print(f"Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng")