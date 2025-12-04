"""
Chương trình chính - Phân tích dữ liệu bán hàng
"""
import os
import pandas as pd
from data_generator import tao_du_lieu_ban_hang
from data_analysis import PhanTichBanHang
from visualization import BieuDoTrucQuan

def tao_thu_muc():
    """Tạo các thư mục cần thiết"""
    os.makedirs('data', exist_ok=True)
    os.makedirs('output', exist_ok=True)

def main():
    """Hàm chính"""
    print("=" * 60)
    print("CHƯƠNG TRÌNH PHÂN TÍCH DỮ LIỆU BÁN HÀNG")
    print("=" * 60)
    print()
    
    # Tạo thư mục
    tao_thu_muc()
    
    # Bước 1: Tạo dữ liệu mẫu
    print("Bước 1: Tạo dữ liệu mẫu...")
    df = tao_du_lieu_ban_hang(1000)
    df.to_csv('data/du_lieu_ban_hang.csv', index=False, encoding='utf-8-sig')
    print(f"✓ Đã tạo {len(df)} bản ghi dữ liệu")
    print(f"✓ Đã lưu vào: data/du_lieu_ban_hang.csv")
    print()
    
    # Hiển thị mẫu dữ liệu
    print("Mẫu dữ liệu:")
    print(df.head(10))
    print()
    
    # Bước 2: Phân tích dữ liệu
    print("\nBước 2: Phân tích dữ liệu...")
    phan_tich = PhanTichBanHang(df)
    
    phan_tich.thong_ke_tong_quan()
    phan_tich.phan_tich_theo_thang()
    phan_tich.phan_tich_theo_san_pham()
    phan_tich.phan_tich_theo_khu_vuc()
    phan_tich.top_san_pham_ban_chay(5)
    phan_tich.phan_tich_theo_quy()
    
    # Bước 3: Xuất báo cáo
    print("\nBước 3: Xuất báo cáo Excel...")
    phan_tich.xuat_bao_cao()
    print()
    
    # Bước 4: Vẽ biểu đồ
    print("Bước 4: Tạo biểu đồ trực quan...")
    bieu_do = BieuDoTrucQuan(df)
    bieu_do.ve_tat_ca_bieu_do()
    
    print("\n" + "=" * 60)
    print("HOÀN THÀNH!")
    print("=" * 60)
    print("\nKết quả đã được lưu vào:")
    print("  - data/du_lieu_ban_hang.csv (Dữ liệu gốc)")
    print("  - output/bao_cao_ban_hang.xlsx (Báo cáo Excel)")
    print("  - output/*.png (Các biểu đồ)")
    print()

if __name__ == '__main__':
    main()
