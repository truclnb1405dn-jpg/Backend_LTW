import os
import django

# Cấu hình môi trường Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'NAILS.settings') # Sửa 'NAILS' nếu tên thư mục dự án của bạn khác
django.setup()

from nails_backend.models import Service

def run():
    services_data = [
        # NAILS
        ("Cắt da", 30, 30000),
        ("Cắt da + sơn gel", 80, 80000),
        ("Fen đầu móng", 30, 30000),
        ("Tráng gương full", 50, 50000),
        ("Mắt mèo", 30, 30000),
        ("Úp móng", 80, 80000),
        ("Nối móng đắp gel", 150, 150000),
        ("Nối móng đắp bột", 200, 200000),
        ("Trang trí", 15, 15000), # Lấy trung bình 5-30
        ("Đính charm, đá", 15, 15000), # Lấy trung bình 5-30

        # NỐI MI
        ("Nối mi tự nhiên", 150, 150000),
        ("Nối mi thiết kế, dày", 180, 180000),
        ("Uốn mi", 120, 120000),
        ("Tháo mi", 30, 30000),

        # GỘI ĐẦU
        ("Gội dầu cơ bản", 30, 30000),
        ("Gội thảo dược", 40, 40000),
        ("Gội dầu cặp", 40, 40000),
        ("Rửa mặt", 15, 5000),
        ("Mát xa mặt", 20, 20000),
        ("Nước nóng", 10, 5000),
        ("Tẩy da chết mặt", 15, 10000),

        # DỊCH VỤ KHÁC
        ("Cạo mặt", 20, 20000),
        ("Chà gót tẩy da chết chân", 60, 60000),
    ]

    print("--- Bắt đầu nhập danh sách dịch vụ ---")
    for name, duration, price in services_data:
        obj, created = Service.objects.get_or_create(
            name=name,
            defaults={'duration': duration, 'price': price}
        )
        if created:
            print(f"✅ Đã thêm: {name}")
        else:
            print(f"ℹ️ Đã tồn tại: {name}")

    print("--- Hoàn thành ---")

if __name__ == "__main__":
    run()