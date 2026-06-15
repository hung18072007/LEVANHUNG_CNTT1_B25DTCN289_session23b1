import os
def create_log_dir(dir_name):
    if not os.path.exists(dir_name):
        os.makedirs(dir_name)
        print(f"Khởi tạo thông tin lưu trữ {dir_name} thành công")
    else : 
        print(f"[INFO] Hệ thống lưu trữ {dir_name} đã sẵn sàng.")")