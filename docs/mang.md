# Mạng và bộ nhớ đệm

Khi bạn mở một địa chỉ HTTPS, trình duyệt cần xác định máy chủ, thiết lập kết nối bảo mật và yêu cầu nội dung. Tốc độ hiển thị còn phụ thuộc vào kích thước ảnh, phông chữ và những tệp đã có trên thiết bị.

## Theo dõi một lần tải trang

1. Mở công cụ nhà phát triển của trình duyệt và chọn **Network**.
2. Tải lại trang. Tìm dòng HTML, sau đó xem các tệp CSS, JavaScript và ảnh.
3. So sánh cột dung lượng truyền ở hai lần tải. Kiểm tra xem có phản hồi 304 hay tệp nào được lấy từ bộ nhớ đệm.

## Hiểu mã phản hồi

| Mã | Ý nghĩa khi kiểm tra website |
| --- | --- |
| 200 | Máy chủ trả về nội dung yêu cầu. |
| 304 | Bản đã lưu còn hợp lệ sau khi xác thực lại. |
| 404 | Đường dẫn không có tài nguyên tương ứng. |

## Khi nội dung cũ vẫn hiện

Một bản HTML đã lưu có thể tham chiếu đến tệp của lần phát hành trước. CloudNote yêu cầu xác thực lại bản lưu qua tiêu đề `Cache-Control`. Với các tệp lớn, có thể đặt tên chứa mã phiên bản để tránh nhầm lẫn giữa các lần cập nhật.

Xem cách [đo quá trình chuyển phiên bản](phat-hanh.md).
