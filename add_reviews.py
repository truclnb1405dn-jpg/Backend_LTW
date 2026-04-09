import os
import django
import random

# Cấu hình môi trường Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'NAILS.settings')
django.setup()

from nails_backend.models import Booking, Review


def create_6_reviews():
    # Lấy danh sách tất cả các booking hiện có
    all_bookings = list(Booking.objects.all())

    if len(all_bookings) < 6:
        print(f"❌ Cảnh báo: Bạn chỉ có {len(all_bookings)} booking. Script sẽ tạo review cho tất cả.")
        bookings_to_review = all_bookings
    else:
        # Lấy ngẫu nhiên 6 booking từ danh sách
        bookings_to_review = random.sample(all_bookings, 6)

    # Danh sách các lời bình luận mẫu
    comments = [
        "Dịch vụ rất tuyệt vời, nhân viên làm rất kỹ!",
        "Móng làm xong rất bền và đẹp, mình sẽ quay lại.",
        "Nhân viên nhiệt tình nhưng đợi hơi lâu một chút.",
        "Giá cả hợp lý, không gian tiệm rất sạch sẽ.",
        "Màu sơn gel rất chuẩn, mình rất ưng ý.",
        "Gội đầu thảo dược rất thư giãn, tay nghề thợ rất tốt.",
        "Làm mi rất tự nhiên, không bị cộm mắt.",
        "Rất hài lòng với thái độ phục vụ của tiệm."
    ]

    print("--- Đang tạo 6 đánh giá (Review) ---")

    count = 0
    for booking in bookings_to_review:
        # Kiểm tra xem booking này đã có review chưa (tránh lỗi OneToOne)
        if hasattr(booking, 'review'):
            print(f"ℹ️ Booking ID {booking.id} đã có đánh giá, bỏ qua.")
            continue

        rating = random.randint(4, 5)  # Đa số là 4-5 sao cho "đẹp" dữ liệu
        comment = random.choice(comments)

        Review.objects.create(
            booking=booking,
            rating=rating,
            comment=comment
        )
        count += 1
        print(f"✅ Đã tạo Review cho Booking ID {booking.id}: {rating} sao.")

    print(f"--- Hoàn thành tạo {count} đánh giá ---")


if __name__ == "__main__":
    create_6_reviews()