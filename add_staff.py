import os
import django

# Cấu hình môi trường (Hãy đảm bảo tên dự án của bạn là 'NAILS')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'NAILS.settings')
django.setup()

from nails_backend.models import User, Employee


def create_more_employees():
    # Danh sách dữ liệu nhân viên mới
    new_staff = [
        {"username": "staff_lan", "name": "Nguyễn Ngọc Lan", "code": "NV002", "gender": "F", "salary": 8000000},
        {"username": "staff_mai", "name": "Lê Thị Tuyết Mai", "code": "NV003", "gender": "F", "salary": 7500000},
        {"username": "staff_tu", "name": "Trần Anh Tú", "code": "NV004", "gender": "M", "salary": 9000000},
        {"username": "staff_vy", "name": "Đặng Thúy Vy", "code": "NV005", "gender": "F", "salary": 8200000},
    ]

    print("--- Đang tạo thêm nhân viên ---")

    for data in new_staff:
        # 1. Tạo User
        user, created = User.objects.get_or_create(
            username=data['username'],
            defaults={
                'full_name': data['name'],
                'role': 'STAFF',
                'is_staff': True  # Cho phép vào admin nếu cần
            }
        )

        if created:
            user.set_password("123456")  # Mật khẩu mặc định
            user.save()

            # 2. Tạo Employee profile
            Employee.objects.create(
                user=user,
                employee_code=data['code'],
                gender=data['gender'],
                salary=data['salary']
            )
            print(f"✅ Đã tạo nhân viên: {data['name']} ({data['code']})")
        else:
            print(f"ℹ️ Username '{data['username']}' đã tồn tại, bỏ qua.")

    print("--- Hoàn thành ---")


if __name__ == "__main__":
    create_more_employees()