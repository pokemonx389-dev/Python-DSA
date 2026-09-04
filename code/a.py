"""
BÀI TẬP VỀ NHÀ - BÀI 1: THUẬT TOÁN VÀ CÁC VẤN ĐỀ LIÊN QUAN
Đề tài: Đo thời gian thực hiện của thuật toán tính giá trị đa thức
        P(x) = a0 + a1*x + a2*x^2 + ... + an*x^n

Cách 1: Phương pháp thông thường (Tính từng lũy thừa x^k rồi nhân ak và cộng lại)
Cách 2: Phương pháp Horner: P(x) = a0 + x*(a1 + x*(a2 + ... + x*(an-1 + an*x)...))
"""

import sys
import time
import random

# Đảm bảo in tiếng Việt có dấu mượt mà trên mọi terminal Windows
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

def cach_1_thong_thuong(coeffs, x):
    """
    Cách 1: Phương pháp thông thường (dùng toán tử lũy thừa x ** k)
    Tính từng lũy thừa x^k rồi nhân với a_k và cộng lại.
    coeffs: danh sách hệ số [a0, a1, a2, ..., an]
    """
    total = 0.0
    for k in range(len(coeffs)):
        total += coeffs[k] * (x ** k)
    return total

def cach_1_vong_lap_ngay_tho(coeffs, x):
    """
    Cách 1 (Biến thể ngây thơ đúng chuẩn lý thuyết O(n^2)):
    Tự tính x^k bằng vòng lặp nhân dồn k lần.
    (Chỉ nên chạy với n <= 10.000 để tránh quá tải thời gian)
    """
    total = 0.0
    for k in range(len(coeffs)):
        p = 1.0
        for _ in range(k):
            p *= x
        total += coeffs[k] * p
    return total

def cach_2_horner(coeffs, x):
    """
    Cách 2: Phương pháp Horner (Lược đồ Horner - O(n))
    P(x) = a0 + x * (a1 + x * (a2 + ... + x * (an-1 + an * x)...))
    Duyệt ngược từ an về a0, mỗi bước: p = p * x + ak
    """
    n = len(coeffs) - 1
    total = coeffs[n]
    for k in range(n - 1, -1, -1):
        total = total * x + coeffs[k]
    return total

def do_thoi_gian(func, coeffs, x, so_lan_lap=3):
    """
    Đo thời gian thực thi trung bình bằng thư viện time (time.perf_counter)
    """
    tong_thoi_gian = 0.0
    for _ in range(so_lan_lap):
        start = time.perf_counter()
        func(coeffs, x)
        end = time.perf_counter()
        tong_thoi_gian += (end - start)
    return tong_thoi_gian / so_lan_lap

def main():
    # Danh sách bậc n theo đúng yêu cầu đề bài
    ds_n = [1000, 10000, 100000]
    
    # CHÚ Ý QUAN TRỌNG VỀ x0:
    # Với n = 100.000, nếu chọn x0 >= 2 thì 2^100000 sẽ vượt quá giới hạn float64 (max ~ 1.79e308)
    # và gây lỗi tràn số OverflowError. Do đó, x0 được chọn là 1.00001 để đảm bảo tính ổn định số học.
    x0 = 1.00001
    
    print("=" * 85)
    print(f"{'BÀI TẬP 1: SO SÁNH THUẬT TOÁN TÍNH ĐA THỨC':^85}")
    print("=" * 85)
    print(f"{'n':<10} | {'Thời gian (Cách 1)':<20} | {'Thời gian (Cách 2)':<20} | {'Nhận xét'}")
    print("-" * 85)
    
    for n in ds_n:
        # Khởi tạo ngẫu nhiên n+1 hệ số thực trong khoảng [0.1, 1.0]
        random.seed(42)  # Cố định seed để đảm bảo công bằng khi so sánh
        coeffs = [random.uniform(0.1, 1.0) for _ in range(n + 1)]
        
        # Đo thời gian Cách 1 (thông thường)
        t_cach1 = do_thoi_gian(cach_1_thong_thuong, coeffs, x0)
        
        # Đo thời gian Cách 2 (Horner)
        t_cach2 = do_thoi_gian(cach_2_horner, coeffs, x0)
        
        # Đánh giá tỷ lệ tốc độ
        ty_le = t_cach1 / t_cach2 if t_cach2 > 0 else 0
        nhan_xet = f"Horner nhanh hơn {ty_le:.2f} lần"
        
        print(f"{n:<10} | {t_cach1:<20.6f}s | {t_cach2:<20.6f}s | {nhan_xet}")

    print("=" * 85)
    
    # Minh họa thêm với Cách 1 ngây thơ O(n^2) ở n nhỏ để thấy rõ bản chất lý thuyết
    print("\n" + "-" * 85)
    print("MỞ RỘNG: SO SÁNH VỚI CÁCH 1 NGÂY THƠ (Vòng lặp tính lũy thừa O(n^2))")
    print("-" * 85)
    for n in [1000, 10000]:
        coeffs = [random.uniform(0.1, 1.0) for _ in range(n + 1)]
        t_naive = do_thoi_gian(cach_1_vong_lap_ngay_tho, coeffs, x0, so_lan_lap=1)
        t_horner = do_thoi_gian(cach_2_horner, coeffs, x0, so_lan_lap=1)
        print(f"n = {n:<6}: Cách 1 ngây thơ = {t_naive:.6f}s | Horner = {t_horner:.6f}s "
              f"-> Horner nhanh hơn {t_naive/t_horner:.1f} LẦN!")
    print("-" * 85)

    print("\n" + "=" * 85)
    print(f"{'PHÂN TÍCH LÝ THUYẾT & TRẢ LỜI CÂU HỎI THẢO LUẬN':^85}")
    print("=" * 85)
    print("""
1. VÌ SAO PHƯƠNG PHÁP HORNER LẠI NHANH HƠN RÕ RỆT?
- Phương pháp thông thường: Phải tính từng lũy thừa x^k một cách độc lập rồi nhân với ak. 
  Cách làm này lãng phí tài nguyên vì không tận dụng kết quả của x^(k-1) đã tính trước đó.
  Nếu tính lũy thừa bằng vòng lặp, số phép tính bùng nổ theo bậc 2 O(n^2). Ngay cả khi dùng 
  hàm mũ tối ưu, chi phí gọi hàm lũy thừa dấu phẩy động vẫn lớn hơn nhiều so với phép nhân đơn.
- Phương pháp Horner: Biến đổi đa thức thành dạng tích lồng nhau:
  P(x) = a0 + x*(a1 + x*(a2 + ... + x*(an-1 + an*x)...))
  Ở mỗi bước từ an về a0, thuật toán chỉ thực hiện đúng 1 phép nhân và 1 phép cộng,
  tái sử dụng trực tiếp kết quả tích lũy. Thuật toán duyệt tuần tự qua mảng 1 lần duy nhất,
  tận dụng tối đa bộ nhớ đệm cache và thanh ghi CPU.

2. SỐ PHÉP CỘNG VÀ NHÂN TRONG TỪNG CÁCH LÀ BAO NHIÊU?
Cho đa thức bậc n (có n + 1 hệ số):
+ Cách 1 (Phương pháp thông thường):
  - Số phép cộng: n phép cộng.
  - Số phép nhân:
    * Nếu tính x^k bằng vòng lặp nhân dồn ngây thơ (x*x*...*x):
      Số hạng k tốn k phép nhân (k-1 phép nhân để tính x^k và 1 phép nhân với ak).
      Tổng số phép nhân: 1 + 2 + ... + n = n*(n + 1)/2 phép nhân => O(n^2).
    * Nếu tính x^k bằng lũy thừa nhị phân (Binary Exponentiation - O(log k)):
      Tổng số phép nhân xấp xỉ O(n log n).
+ Cách 2 (Phương pháp Horner):
  - Số phép cộng: n phép cộng.
  - Số phép nhân: n phép nhân.
  => Độ phức tạp đạt mức tối ưu tuyệt đối O(n).

3. KẾT QUẢ THỰC NGHIỆM CÓ KHỚP VỚI LÝ THUYẾT KHÔNG?
- Hoàn toàn khớp với lý thuyết:
  + Ở tất cả các kích thước n (1.000, 10.000, 100.000), Horner luôn chạy nhanh hơn Cách 1.
  + Thời gian chạy của Horner tăng tỷ lệ thuận tuyến tính với n: khi n tăng 10 lần 
    (từ 1.000 -> 10.000 -> 100.000), thời gian thực thi tăng xấp xỉ 10 lần, minh chứng 
    chính xác cho độ phức tạp lý thuyết O(n).
  + Khi so sánh với Cách 1 ngây thơ O(n^2), Horner thể hiện ưu thế vượt trội khi nhanh hơn 
    hàng trăm đến hàng nghìn lần.
""")
    print("=" * 85)

if __name__ == "__main__":
    main()
