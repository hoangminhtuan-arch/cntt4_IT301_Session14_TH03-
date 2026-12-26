# 

# **Phân tích và thiết kế: đơn thuốc An Khang**

## **1\. Input / Output**

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Thông báo lỗi |
| ----- | ----- | ----- | ----- |
| **Tạo đơn** | **Số điện thoại, danh sách thuốc** | **Tạo mã đơn DTxxxx** | **Sai số điện thoại, sai dạng thuốc, thuốc lặp** |
| **Tra cứu đơn** | **Số điện thoại, chọn 1** | **Danh sách mã đơn** | **Khách chưa có đơn** |
| **Thuốc mua nhiều nhất** | **Số điện thoại, chọn 2** | **Mã thuốc và tổng số lượng** | **Khách chưa có đơn** |
| **Hủy đơn** | **Mã đơn** | **Xóa đơn, trả về số điện thoại khách** | **Không có đơn DTxxxx** |
| **Thoát** | **Chọn 4** | **Kết thúc chương trình** | **Không có** |

## **2\. Luồng chương trình**

**Khởi tạo sổ đơn bằng make\_book().**

**Hiển thị menu và nhập lựa chọn.**

**Nếu chọn 1: Nhập số điện thoại, thuốc, kiểm tra dữ liệu rồi tạo đơn.**

**Nếu chọn 2: Nhập số điện thoại, chọn xem danh sách đơn hoặc thuốc mua nhiều nhất.**

**Nếu chọn 3: Nhập mã đơn và thực hiện hủy.**

**Nếu chọn 4: Thoát chương trình.**

**Nếu nhập sai, thông báo lỗi và quay lại menu.**

## **3\. Hai dict sau từng thao tác**

| Thao tác | orders | by\_phone |
| ----- | ----- | ----- |
| **Ban đầu** | **DT0001, DT0002, DT0003** | **0912345678: \[DT0001, DT0003\]; 0987654321: \[DT0002\]** |
| **Tra cứu khách 0912345678** | **Không đổi** | **Không đổi** |
| **Tra thuốc mua nhiều nhất** | **Không đổi** | **Không đổi** |
| **Tạo đơn lỗi (thuốc trùng)** | **Không đổi** | **Không đổi** |
| **Tạo đơn lỗi (sai dạng thuốc)** | **Không đổi** | **Không đổi** |
| **Tạo đơn thành công DT0004 cho 0987654321** | **Thêm DT0004** | **0987654321: \[DT0002, DT0004\]** |
| **Tra khách chưa có đơn** | **Không đổi** | **Không đổi** |
| **Hủy DT0001** | **Xóa DT0001** | **0912345678: \[DT0003\]** |
| **Hủy DT0009 không tồn tại** | **Không đổi** | **Không đổi** |
| **Tra cứu lại 0912345678** | **Không đổi** | **Không đổi** |

## **4\. Thời điểm tạo mã đơn; Big-O tra theo khách**

**Thời điểm tạo mã: Chỉ tạo mã đơn sau khi kiểm tra số điện thoại và danh sách thuốc hợp lệ. Nếu dữ liệu sai thì không tăng mã đơn.**

**Tra cứu bằng dict: Trung bình**

**O(1)**

***O*****(1) để tìm khách,**

**O(k)**

***O*****(*k*) để lấy danh sách k đơn.**

**Duyệt list toàn bộ:**

**O(n)**

***O*****(*n*), với n là tổng số đơn.**

