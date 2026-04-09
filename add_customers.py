import os
import django

# Cấu hình môi trường Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'NAILS.settings')
django.setup()

from nails_backend.models import User, Customer


def create_customers():
    # Danh sách dữ liệu khách hàng mới
    new_customers = [
        {"username": "khach02", "name": "Hoàng Thu Hà", "code": "KH002", "phone": "0912345678"},
        {"username": "khach03", "name": "Phạm Diệu Linh", "code": "KH003", "phone": "0987654321"},
    ]

    print("--- Đang tạo thêm khách hàng ---")

    for data in new_customers:
        # 1. Tạo User với Role là CUSTOMER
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

            # 2. Tạo Customer profile liên kết với User
            Customer.objects.create(
                user=user,
                customer_code=data['code']
            )
            print(f"✅ Đã tạo khách hàng: {data['name']} ({data['code']})")
        else:
            print(f"ℹ️ Username '{data['username']}' đã tồn tại, bỏ qua.")

    print("--- Hoàn thành ---")


if __name__ == "__main__":
    create_customers()