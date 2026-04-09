import os
import django
from datetime import date, timedelta
import random

# Cấu hình môi trường Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'NAILS.settings')
django.setup()

from nails_backend.models import Promotion, Service


def create_promotions():
    # Lấy danh sách dịch vụ hiện có để gán khuyến mãi
    all_services = list(Service.objects.all())
    if not all_services:
        print("❌ Lỗi: Bạn cần nhập danh sách dịch vụ trước khi tạo khuyến mãi!")
        return

    # Danh sách 7 khuyến mãi mẫu
    promo_list = [
        # 3 Cái đã ngưng hoạt động (Ngày kết thúc là quá khứ)
        {"name": "Khai trương hồng phát", "type": "PERCENT", "value": 20, "days_ago_start": 60, "days_ago_end": 30,
         "status": "EXPIRED"},
        {"name": "Chào mừng 8/3", "type": "AMOUNT", "value": 20000, "days_ago_start": 40, "days_ago_end": 35,
         "status": "EXPIRED"},
        {"name": "Giờ vàng giá sốc tháng 3", "type": "PERCENT", "value": 50, "days_ago_start": 30, "days_ago_end": 20,
         "status": "EXPIRED"},

        # 4 Cái còn hiệu lực (Ngày kết thúc là tương lai)
        {"name": "Ưu đãi tháng 4", "type": "PERCENT", "value": 10, "days_ago_start": 5, "days_ahead_end": 20,
         "status": "ACTIVE"},
        {"name": "Combo Gội đầu thư giãn", "type": "AMOUNT", "value": 15000, "days_ago_start": 2, "days_ahead_end": 15,
         "status": "ACTIVE"},
        {"name": "Tri ân khách hàng thân thiết", "type": "PERCENT", "value": 15, "days_ago_start": 1,
         "days_ahead_end": 30, "status": "ACTIVE"},
        {"name": "Cuối tuần rực rỡ", "type": "PERCENT", "value": 5, "days_ago_start": 0, "days_ahead_end": 3,
         "status": "ACTIVE"},
    ]

    print("--- Đang tạo danh sách khuyến mãi ---")

    today = date.today()

    for p in promo_list:
        # Chọn ngẫu nhiên một dịch vụ để áp dụng
        service = random.choice(all_services)

        # Tính toán ngày
        if "days_ago_end" in p:
            start_date = today - timedelta(days=p["days_ago_start"])
            end_date = today - timedelta(days=p["days_ago_end"])
        else:
            start_date = today - timedelta(days=p["days_ago_start"])
            end_date = today + timedelta(days=p["days_ahead_end"])

        obj, created = Promotion.objects.get_or_create(
            name=p["name"],
            defaults={
                'service': service,
                'promo_type': p["type"],
                'value': p["value"],
                'start_date': start_date,
                'end_date': end_date,
                'status': p["status"],
                'conditions': f"Áp dụng cho dịch vụ {service.name}"
            }
        )

        if created:
            print(f"✅ Đã tạo: {p['name']} (Trạng thái: {p['status']})")
        else:
            print(f"ℹ️ Khuyến mãi '{p['name']}' đã tồn tại.")

    print("--- Hoàn thành ---")


if __name__ == "__main__":
    create_promotions()