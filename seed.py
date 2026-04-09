import os
import django
from datetime import time, date

# Thiết lập môi trường Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'NAILS.settings')  # Thay 'NAILS' bằng tên thư mục cài đặt của bạn
django.setup()

from nails_backend.models import User, Service, Employee, Customer, Booking


def seed_data():
    print("Đang khởi tạo dữ liệu mẫu...")

    # 1. Tạo Dịch vụ
    s1, _ = Service.objects.get_or_create(name="Sơn Gel", duration=45, price=200000)
    s2, _ = Service.objects.get_or_create(name="Cắt da tay", duration=20, price=50000)
    s3, _ = Service.objects.get_or_create(name="Nối mi", duration=60, price=350000)
    print("- Đã tạo xong danh sách dịch vụ.")

    # 5. Tạo User Manager (Quản lý)
    u_man, created = User.objects.get_or_create(username="quanly", role="MANAGER")
    if created:
        u_man.set_password("quanly123")
        u_man.full_name = "Nguyen Minh Khue"
        u_man.is_staff = True  # Cho phép đăng nhập vào trang Admin
        u_man.is_superuser = True  # Cấp quyền tối cao
        u_man.save()
    print("- Đã tạo xong tài khoản Quản lý (Admin).")

    # 2. Tạo User & Employee (Nhân viên)
    u_emp, created = User.objects.get_or_create(username="nhanvien01", role="STAFF")
    if created:
        u_emp.set_password("123456")
        u_emp.full_name = "Nguyễn Thị A"
        u_emp.save()
        Employee.objects.create(user=u_emp, employee_code="NV001", gender="F", salary=7000000)
    print("- Đã tạo xong nhân viên.")

    # 3. Tạo User & Customer (Khách hàng)
    u_cus, created = User.objects.get_or_create(username="khachhang01", role="CUSTOMER")
    if created:
        u_cus.set_password("123456")
        u_cus.full_name = "Trần Thị A"
        u_cus.save()
        Customer.objects.create(user=u_cus, customer_code="KH001")
    print("- Đã tạo xong khách hàng.")

    # 4. Tạo Lịch đặt (Booking) mẫu
    emp = Employee.objects.get(employee_code="NV001")
    cus = Customer.objects.get(customer_code="KH001")

    Booking.objects.create(
        customer=cus,
        employee=emp,
        service=s1,
        booking_date=date.today(),
        start_time=time(9, 0),
        end_time=time(10, 0),
        total_price=s1.price,
        status="CONFIRMED"
    )
    print("- Đã tạo xong 1 lịch đặt mẫu.")
    print("--- HOÀN THÀNH ---")


if __name__ == '__main__':
    seed_data()