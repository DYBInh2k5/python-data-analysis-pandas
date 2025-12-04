"""
Module phân tích dữ liệu
"""
import pandas as pd
import numpy as np

class PhanTichBanHang:
    """Class chứa các phương thức phân tích dữ liệu bán hàng"""
    
    def __init__(self, df):
        """
        Khởi tạo với DataFrame
        
        Args:
            df: DataFrame chứa dữ liệu bán hàng
        """
        self.df = df
    
    def thong_ke_tong_quan(self):
        """Thống kê tổng quan về dữ liệu"""
        print("=" * 60)
        print("THỐNG KÊ TỔNG QUAN")
        print("=" * 60)
        print(f"Tổng số đơn hàng: {len(self.df):,}")
        print(f"Tổng doanh thu: {self.df['Tổng tiền'].sum():,.0f} VNĐ")
        print(f"Doanh thu trung bình/đơn: {self.df['Tổng tiền'].mean():,.0f} VNĐ")
        print(f"Số lượng sản phẩm bán ra: {self.df['Số lượng'].sum():,}")
        print()
    
    def phan_tich_theo_thang(self):
        """Phân tích doanh thu theo tháng"""
        doanh_thu_thang = self.df.groupby('Tháng').agg({
            'Tổng tiền': 'sum',
            'Số lượng': 'sum'
        }).round(0)
        
        print("=" * 60)
        print("DOANH THU THEO THÁNG")
        print("=" * 60)
        print(doanh_thu_thang)
        print()
        
        return doanh_thu_thang
    
    def phan_tich_theo_san_pham(self):
        """Phân tích theo sản phẩm"""
        san_pham_stats = self.df.groupby('Sản phẩm').agg({
            'Tổng tiền': 'sum',
            'Số lượng': 'sum'
        }).sort_values('Tổng tiền', ascending=False)
        
        print("=" * 60)
        print("PHÂN TÍCH THEO SẢN PHẨM")
        print("=" * 60)
        print(san_pham_stats)
        print()
        
        return san_pham_stats

    def phan_tich_theo_khu_vuc(self):
        """Phân tích theo khu vực"""
        khu_vuc_stats = self.df.groupby('Khu vực').agg({
            'Tổng tiền': 'sum',
            'Số lượng': 'sum'
        }).sort_values('Tổng tiền', ascending=False)
        
        print("=" * 60)
        print("PHÂN TÍCH THEO KHU VỰC")
        print("=" * 60)
        print(khu_vuc_stats)
        print()
        
        return khu_vuc_stats
    
    def top_san_pham_ban_chay(self, top_n=5):
        """Tìm top sản phẩm bán chạy nhất"""
        top_sp = self.df.groupby('Sản phẩm')['Số lượng'].sum().sort_values(ascending=False).head(top_n)
        
        print("=" * 60)
        print(f"TOP {top_n} SẢN PHẨM BÁN CHẠY NHẤT")
        print("=" * 60)
        for i, (san_pham, so_luong) in enumerate(top_sp.items(), 1):
            print(f"{i}. {san_pham}: {so_luong:,} sản phẩm")
        print()
        
        return top_sp
    
    def phan_tich_theo_quy(self):
        """Phân tích doanh thu theo quý"""
        doanh_thu_quy = self.df.groupby('Quý').agg({
            'Tổng tiền': 'sum',
            'Số lượng': 'sum'
        })
        
        print("=" * 60)
        print("DOANH THU THEO QUÝ")
        print("=" * 60)
        print(doanh_thu_quy)
        print()
        
        return doanh_thu_quy
    
    def xuat_bao_cao(self, ten_file='output/bao_cao_ban_hang.xlsx'):
        """Xuất báo cáo ra file Excel"""
        with pd.ExcelWriter(ten_file, engine='openpyxl') as writer:
            # Sheet tổng quan
            thong_ke = pd.DataFrame({
                'Chỉ số': ['Tổng đơn hàng', 'Tổng doanh thu', 'Doanh thu TB/đơn'],
                'Giá trị': [
                    len(self.df),
                    self.df['Tổng tiền'].sum(),
                    self.df['Tổng tiền'].mean()
                ]
            })
            thong_ke.to_excel(writer, sheet_name='Tổng quan', index=False)
            
            # Sheet theo tháng
            self.phan_tich_theo_thang().to_excel(writer, sheet_name='Theo tháng')
            
            # Sheet theo sản phẩm
            self.phan_tich_theo_san_pham().to_excel(writer, sheet_name='Theo sản phẩm')
            
            # Sheet theo khu vực
            self.phan_tich_theo_khu_vuc().to_excel(writer, sheet_name='Theo khu vực')
            
            # Sheet dữ liệu gốc
            self.df.to_excel(writer, sheet_name='Dữ liệu gốc', index=False)
        
        print(f"✓ Đã xuất báo cáo ra file: {ten_file}")
