# Dictionary employee gồm những key "employee_id", "full_name", "department", "status"
# Vì sao dòng sau gây lỗi?employee_id = employee[0]. Bởi vì dictionary không sử dụng index để truy cập dữ liệu và dùng value
# Dictionary có truy cập phần tử bằng index giống list không? Không. Dictionary truy cập phần tử bằng value
# Muốn lấy mã nhân viên "NV001", cần viết lệnh emloyedd_id = employee["employee_id"]
# Vì sao dòng sau gây lỗi?full_name = employee["name"]. Bởi vì đây là lấy key trong list/tuple chứ không phải lấy giá trị trong employee
# Key đúng để lấy họ tên nhân viên là gì? full_name = employee["full_name"]
# Vì sao dòng sau chưa cập nhật đúng trạng thái nhân viên?employee["employee_status"] = "official". Bởi vì trong dictionary không có key employee_status nên khi chạy máy không báo lỗi nó chỉ thêm key đó vào dưới của list
# Muốn cập nhật trạng thái nhân viên, cần dùng employee["status"] = "Trạng thái muốn cập nhật"
# Vì sao dòng sau gây lỗi?employee.append("base_salary", 15000000). Bởi vì dữ liệu đang được lưu dưới trạng thái dictionary. append() chỉ sử dụng trong list nên sẽ gây ra lỗi
# Dictionary có phương thức append() không? Không dictionary được lưu dưới dạng key-value nên không có phương thức append()
# Muốn thêm lương cơ bản base_salary bằng 15000000, cần viết lệnh: employee ["base_salary"] = 15000000
# Vì sao dòng sau gây lỗi?del employee["team"]. Bởi vì trong dictionary không có key team.Dictionary chỉ xóa những key có trong dictionary
# Muốn xóa thông tin phòng ban, cần dùng key: del employee["department"]


# Python code


# Thông tin nhân viên ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# Lấy mã nhân viên
employee_id = employee["employee_id"]

# Lấy họ tên nhân viên
full_name = employee["full_name"]

# Cập nhật trạng thái nhân viên
employee["status"] = "official"

# Thêm lương cơ bản
employee ["base_salary"] = 15000000

# Xóa phòng ban
del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)