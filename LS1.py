# duyệt theo cách này khiến báo cáo ko gom dữ liệu theo từng chi nhánh vì vòng lặp bên ngoài là theo tháng nên sẽ bị gom nhóm theo tháng
# Theo nghiệp vụ thì nên duyệt theo chi nhánh ở vong lặp ngoài và duyệt theo tháng ở vòng lặp trong

branch_count = int(input('Nhap so luong chi nhanh: '))
month_count = 3

for branch in range (1, branch_count + 1):
    for month in range(1, month_count + 1):
        revenue = int(input(f'Nhap doanh thu chi nhah {branch}, thang {month}: '))
        print(f'Chi nhanh {branch}, thang {month}: {revenue} trieu dong')

# for branch in range(1, branch_count + 1):
#     for month in range(1, month_count + 1):
#         print(f'Chi nhanh {branch}, thang {month}: {revenue} trieu dong')