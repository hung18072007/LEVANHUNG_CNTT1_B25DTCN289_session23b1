from math import radians, sin, cos, sqrt, atan2

def calculate_distance(lat1, lon1, lat2, lon2):
    """
    Tính khoảng cách giữa 2 điểm tọa độ (km) bằng công thức Haversine.
    Sử dụng tên biến chuẩn lat1, lon1, lat2, lon2 và tính toán cơ bản, dễ hiểu.
    """
    # Bước 1: Đổi tọa độ từ độ sang radians
    lat1_rad = radians(lat1)
    lon1_rad = radians(lon1)
    lat2_rad = radians(lat2)
    lon2_rad = radians(lon2)

    # Bước 2: Tính độ lệch vĩ độ và kinh độ
    delta_lat = lat2_rad - lat1_rad
    delta_lon = lon2_rad - lon1_rad

    # Bước 3: Tính toán các thành phần công thức
    phan_vido = sin(delta_lat / 2) ** 2
    phan_kinhdo = cos(lat1_rad) * cos(lat2_rad) * (sin(delta_lon / 2) ** 2)
    
    tong_thanh_phan = phan_vido + phan_kinhdo
    
    # Tính góc ở tâm giữa hai điểm
    goc_o_tam = 2 * atan2(sqrt(tong_thanh_phan), sqrt(1 - tong_thanh_phan))

    # Bước 4: Nhân trực tiếp với bán kính Trái Đất (6371) để ra số km
    ket_qua_km = 6371 * goc_o_tam
    
    return ket_qua_km