import os
import django
import random
from datetime import datetime, date, time, timedelta

# Cấu hình môi trường Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'NAILS.settings')
django.setup()

from nails_backend.models import Booking, Customer, Employee, Service


def create_9_bookings():
    # Lấy toàn bộ dữ liệu hiện có
    customers = list(Customer.objects.all())
    employees = list(Employee.objects.all())
    services = list(Service.objects.all())

    if not customers or not employees or not services:
        print("❌ Lỗi: Bạn cần có ít nhất 1 Khách hàng, 1 Nhân viên và 1 Dịch vụ trong DB!")
        return

    statuses = ['PENDING', 'CONFIRMED', 'COMPLETED', 'CANCELED']

    print("--- Đang tạo 9 lịch đặt (Booking) ---")

    for i in range(9):
        # Chọn ngẫu nhiên các đối tượng
        customer = random.choice(customers)
        employee = random.choice(employees)
        service = random.choice(services)

        # Tạo ngày đặt (trong khoảng 7 ngày trước đến 7 ngày sau)
        booking_date = date.today() + timedelta(days=random.randint(-7, 7))

        # Tạo giờ bắt đầu ngẫu nhiên từ 8h đến 20h
        start_hour = random.randint(8, 20)
        start_time = time(start_hour, 0)

        # Tính giờ kết thúc (dựa trên duration của dịch vụ)
        # Vì model end_time là TimeField, ta tính toán qua datetime
        dummy_dt = datetime.combine(date.today(), start_time) + timedelta(minutes=service.duration)
        end_time = dummy_dt.time()

        # Chọn trạng thái ngẫu nhiên
        status = random.choice(statuses)

        # Tạo Booking
        Booking.objects.create(
            customer=customer,
            employee=employee,
            service=service,
            booking_date=booking_date,
            start_time=start_time,
            end_time=end_time,
            total_price=service.price,
            status=status
        )
        print(f"✅ Booking {i + 1}: Khách {customer.user.full_name} - Dịch vụ {service.name} ({status})")

    print("--- Hoàn thành tạo 9 lịch đặt ---")


if __name__ == "__main__":
    create_9_bookings()