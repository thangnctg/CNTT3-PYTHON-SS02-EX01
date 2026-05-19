print("--- EMERGENCY TRIAGE SYSTEM ---")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

# Hệ thống phân loại ưu tiên đã được sửa lại thứ tự logic
if heart_rate > 120:
    # Kiểm tra mức Đỏ trước vì đây là điều kiện ngặt nghèo nhất
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    # Các trường hợp từ 101 đến 120 sẽ rơi vào đây
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate < 60:
    # Nhịp tim chậm
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    # Nhịp tim ổn định (từ 60 đến 100)
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")