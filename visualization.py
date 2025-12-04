"""
Module vẽ biểu đồ trực quan
"""
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Cấu hình font tiếng Việt
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False

class BieuDoTrucQuan:
    """Class vẽ các biểu đồ phân tích"""
    
    def __init__(self, df):
        """
        Khởi tạo với DataFrame
        
        Args:
            df: DataFrame chứa dữ liệu bán hàng
        """
        self.df = df
        sns.set_style("whitegrid")
    
    def ve_doanh_thu_theo_thang(self):
        """Vẽ biểu đồ doanh thu theo tháng"""
        doanh_thu_thang = self.df.groupby('Tháng')['Tổng tiền'].sum() / 1_000_000
        
        plt.figure(figsize=(12, 6))
        plt.bar(doanh_thu_thang.index, doanh_thu_thang.values, color='steelblue')
        plt.xlabel('Thang', fontsize=12)
        plt.ylabel('Doanh thu (trieu VND)', fontsize=12)
        plt.title('Doanh thu theo thang', fontsize=14, fontweight='bold')
        plt.xticks(range(1, 13))
        plt.grid(axis='y', alpha=0.3)
        
        for i, v in enumerate(doanh_thu_thang.values):
            plt.text(i+1, v, f'{v:.0f}', ha='center', va='bottom')
        
        plt.tight_layout()
        plt.savefig('output/doanh_thu_theo_thang.png', dpi=300, bbox_inches='tight')
        print("✓ Da luu bieu do: output/doanh_thu_theo_thang.png")
        plt.close()
    
    def ve_top_san_pham(self, top_n=10):
        """Vẽ biểu đồ top sản phẩm bán chạy"""
        top_sp = self.df.groupby('Sản phẩm')['Tổng tiền'].sum().sort_values(ascending=True).tail(top_n) / 1_000_000
        
        plt.figure(figsize=(10, 8))
        plt.barh(range(len(top_sp)), top_sp.values, color='coral')
        plt.yticks(range(len(top_sp)), top_sp.index)
        plt.xlabel('Doanh thu (trieu VND)', fontsize=12)
        plt.title(f'Top {top_n} san pham theo doanh thu', fontsize=14, fontweight='bold')
        plt.grid(axis='x', alpha=0.3)
        
        for i, v in enumerate(top_sp.values):
            plt.text(v, i, f' {v:.0f}', va='center')
        
        plt.tight_layout()
        plt.savefig('output/top_san_pham.png', dpi=300, bbox_inches='tight')
        print("✓ Da luu bieu do: output/top_san_pham.png")
        plt.close()

    def ve_phan_bo_khu_vuc(self):
        """Vẽ biểu đồ tròn phân bố theo khu vực"""
        khu_vuc_data = self.df.groupby('Khu vực')['Tổng tiền'].sum()
        
        plt.figure(figsize=(10, 8))
        colors = sns.color_palette('pastel')[0:len(khu_vuc_data)]
        plt.pie(khu_vuc_data.values, labels=khu_vuc_data.index, autopct='%1.1f%%',
                startangle=90, colors=colors)
        plt.title('Phan bo doanh thu theo khu vuc', fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        plt.savefig('output/phan_bo_khu_vuc.png', dpi=300, bbox_inches='tight')
        print("✓ Da luu bieu do: output/phan_bo_khu_vuc.png")
        plt.close()
    
    def ve_xu_huong_theo_quy(self):
        """Vẽ biểu đồ xu hướng theo quý"""
        doanh_thu_quy = self.df.groupby('Quý')['Tổng tiền'].sum() / 1_000_000
        
        plt.figure(figsize=(10, 6))
        plt.plot(doanh_thu_quy.index, doanh_thu_quy.values, marker='o', 
                linewidth=2, markersize=10, color='green')
        plt.xlabel('Quy', fontsize=12)
        plt.ylabel('Doanh thu (trieu VND)', fontsize=12)
        plt.title('Xu huong doanh thu theo quy', fontsize=14, fontweight='bold')
        plt.xticks([1, 2, 3, 4])
        plt.grid(True, alpha=0.3)
        
        for i, v in enumerate(doanh_thu_quy.values):
            plt.text(i+1, v, f'{v:.0f}', ha='center', va='bottom')
        
        plt.tight_layout()
        plt.savefig('output/xu_huong_theo_quy.png', dpi=300, bbox_inches='tight')
        print("✓ Da luu bieu do: output/xu_huong_theo_quy.png")
        plt.close()
    
    def ve_tat_ca_bieu_do(self):
        """Vẽ tất cả các biểu đồ"""
        print("\nDang ve cac bieu do...")
        self.ve_doanh_thu_theo_thang()
        self.ve_top_san_pham()
        self.ve_phan_bo_khu_vuc()
        self.ve_xu_huong_theo_quy()
        print("\n✓ Da ve xong tat ca bieu do!")
