"""
Module tạo dữ liệu mẫu cho phân tích
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def tao_du_lieu_ban_hang(so_dong=1000):
    """
    Tạo dữ liệu bán hàng mẫu
    
    Args:
        so_dong: Số lượng bản ghi cần tạo
        
    Returns:
        DataFrame chứa dữ liệu bán hàng
    """
    np.random.seed(42)
    random.seed(42)
    
    # Danh sách sản phẩm
    san_pham = ['Laptop', 'Điện thoại', 'Tai nghe', 'Chuột', 'Bàn phím', 
                'Màn hình', 'USB', 'Ổ cứng', 'Webcam', 'Loa']
    
    # Danh sách khu vực
    khu_vuc = ['Hà Nội', 'TP.HCM', 'Đà Nẵng', 'Cần Thơ', 'Hải Phòng']
    
    # Tạo ngày ngẫu nhiên trong năm 2024
    ngay_bat_dau = datetime(2024, 1, 1)
    ngay_ket_thuc = datetime(2024, 12, 31)
    
    du_lieu = {
        'Ngày': [ngay_bat_dau + timedelta(days=random.randint(0, 365)) 
                 for _ in range(so_dong)],
        'Sản phẩm': [random.choice(san_pham) for _ in range(so_dong)],
        'Khu vực': [random.choice(khu_vuc) for _ in range(so_dong)],
        'Số lượng': np.random.randint(1, 20, so_dong),
        'Đơn giá': np.random.randint(100000, 30000000, so_dong)
    }
    
    df = pd.DataFrame(du_lieu)
    df['Tổng tiền'] = df['Số lượng'] * df['Đơn giá']
    df['Tháng'] = df['Ngày'].dt.month
    df['Quý'] = df['Ngày'].dt.quarter
    
    return df

if __name__ == '__main__':
    df = tao_du_lieu_ban_hang()
    print("Dữ liệu mẫu đã được tạo:")
    print(df.head())
    print(f"\nTổng số bản ghi: {len(df)}")
