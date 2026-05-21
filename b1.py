num_branches = int(input("Nhập số chi nhánh: "))
num_months = int(input("Nhập số tháng: "))

for i in range(1, num_branches + 1):
    print(f"\n--- Nhập dữ liệu cho chi nhánh {i} ---")
    tong = 0
    for j in range(1, num_months + 1):
        revenue = int(input(f"Doanh thu chi nhánh {i}, tháng {j}: "))
        print(f"Chi nhánh {i}, tháng {j}: {revenue} triệu đồng")
        tong += revenue
    print(f"Tổng doanh thu chi nhánh {i}: {tong} triệu đồng")
    print(f"Doanh thu trung bình: {tong/num_months:.2f} triệu đồng")
