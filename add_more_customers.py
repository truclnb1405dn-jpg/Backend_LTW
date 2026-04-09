import os
import django

# Cấu hình môi trường Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'NAILS.settings')
django.setup()

from nails_backend.models import User, Customer


def add_3_more_customers():
    # Danh sách 3 khách hàng tiếp theo
    more_customers = [
        {"username": "khach_quynh", "name": "Lê Như Quỳnh", "code": "KH004", "phone": "0334556677"},
        {"username": "khach_minh", "name": "Nguyễn Quang Minh", "code": "KH005", "phone": "0355667788"},
        {"username": "khach_thanh", "name": "Vũ Tuyết Thanh", "code": "KH006", "phone": "0399112233"},
    ]

    print("--- Đang tạo thêm 3 khách hàng mới ---")

    for data in more_customers:
        # 1. Tạo User
        user, created = User.objects.get_or_create(
            username=data['username'],
            defaults={
                'full_name': data['name'],
                'role': 'CUSTOMER',
                'phone_number': data['phone']
            }
        )

        if created:
            user.set_password("123456")  # Mật khẩu mặc định
            user.save()

            # 2. Tạo Customer profile
            Customer.objects.create(
                user=user,
                customer_code=data['code']
            )
            print(f"✅ Đã tạo khách hàng: {data['name']} ({data['code']})")
        else:
            print(f"ℹ️ Username '{data['username']}' đã tồn tại, bỏ qua.")

    print("--- Hoàn thành ---")


if __name__ == "__main__":
    add_3_more_customers()