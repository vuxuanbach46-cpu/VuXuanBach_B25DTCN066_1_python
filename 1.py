# Danh sách đơn hàng ban đầu
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
delivery_orders.append("GE004")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
delivery_orders.insert(0, "GE000")

# Sửa mã đơn hàng GE002 thành GE002-UPDATED
delivery_orders[2] = "GE002-UPDATED"

# Xóa đơn hàng bị khách hủy
delivery_orders.remove('GE003-CANCEL')

# Lấy đơn hàng cuối cùng ra để bàn giao cho tài xế khác
transferred_order = delivery_orders.pop()

print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)


# Sau khi chạy delivery_orders.insert(0, "GE000") thì danh sách đã có thêm GE000 vào đầu danh sách
# Sau khi chèn "GE000" vào đầu danh sách, "GE002" đang nằm ở index 2 nên nếu vẫn để index là 1 thì sẽ sửa nhầm đơn hàng dẫn đến sai
# Phương thức remove xóa theo giá trị 
# Muốn xóa đơn hàng biết delivery_orders.remove('GE003-CANCEL')
# Chương trình báo lỗi vì biến transferred_order trước đó không tồn tại
# delivery_orders.pop(3)