""" 1. Tại sao from math import * là Anti-pattern?
    Gây xung đột: Nó nạp toàn bộ hàm của thư viện math vào file. Nếu bạn vô tình viết một hàm trùng tên (như sqrt), hàm cũ sẽ bị ghi đè gây sai số mà không có cảnh báo.
    Khó đọc code: Người khác nhìn vào không biết hàm đó được lấy từ thư viện nào.
    Cách sửa an toàn: Chỉ import đúng những hàm cần dùng: from math import radians, sin, cos, sqrt, atan2. 

2. Tệp cấu hình tạo Package là gì?
    Là tệp __init__.py.
    Vai trò: Báo cho Python biết thư mục này là một gói (Package) chứa các module,
    từ đó cho phép ta dùng lệnh import để gọi các hàm từ thư mục này sang thư mục khác. Tệp này thường được để trống.


rikkei_logistics/
│
├── core/
│   ├── __init__.py 
│   ├── geo_calculator.py
│   └── time_estimator.py
│
├── utils/
│   ├── __init__.py 
│   └── file_helper.py 
│
└── main.py 
"""


from datetime import datetime
from utils.file_helper import create_log_dir
from core.geo_calculator import calculate_distance
from core.time_estimator import predict_eta


shipments = [
    {
        "id": "TRK-001", 
        "from_lat": 21.0285, "from_lon": 105.8542, 
        "to_lat": 10.8231, "to_lon": 106.6297,     
        "depart": "2026-06-10 08:00:00", 
        "deadline": "2026-06-11 12:00:00"
    },
    {
        "id": "TRK-002", 
        "from_lat": 21.0285, "from_lon": 105.8542, 
        "to_lat": 16.0544, "to_lon": 108.2022,     
        "depart": "2026-06-10 09:30:00", 
        "deadline": "2026-06-10 15:00:00"
    },
]

def main():
    print("====== HỆ THỐNG ĐIỀU PHỐI RIKKEI LOGISTICS =======")
    create_log_dir("logs")
    print("-" * 75)

    for s in shipments:
        distance = calculate_distance(s["from_lat"], s["from_lon"], s["to_lat"], s["to_lon"])
        
        eta = predict_eta(s["depart"], distance)
        
        deadline_dt = datetime.strptime(s["deadline"], "%Y-%m-%d %H:%M:%S")
        
        print(f"[CHUYẾN XE {s['id']}]")
        print(f" + Khoảng cách vận chuyển: {distance:.2f} km")
        print(f" + Thời gian khởi hành: {s['depart']}")
        print(f" + Dự kiến cập bến (ETA): {eta.strftime('%Y-%m-%d %H:%M:%S')}")
        
        # 4. Kiểm tra xem có bị trễ deadline không
        if eta <= deadline_dt:
            print(" + Trạng thái: 🟢 AN TOÀN (Kịp tiến độ trước deadline)")
        else:
            print(f" + Trạng thái: 🔴 CẢNH BÁO (Trễ hạn! Deadline yêu cầu lúc {s['deadline'][11:]})")
        print()

    print("=" * 56)

if __name__ == "__main__":
    main()