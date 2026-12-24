# Vùng và tính sẵn sàng

Một vùng Azure tập hợp các trung tâm dữ liệu trong một khu vực địa lý. Vùng khả dụng là nhóm trung tâm dữ liệu có hệ thống nguồn điện, làm mát và mạng được bố trí để hạn chế lỗi chung trong cùng một vùng Azure.

## Chọn vị trí triển khai

1. Kiểm tra dịch vụ có hỗ trợ vùng dự kiến và thuê bao có được phép tạo tài nguyên tại đó hay không.
2. Xác định người đọc ở đâu, dữ liệu có ràng buộc vị trí nào và dịch vụ phân phối nội dung như thế nào.
3. Đo thời gian phản hồi từ mạng của người đọc. Khoảng cách trên bản đồ chỉ là một yếu tố.

## Điểm phân phối nội dung

Azure Static Web Apps phân phối tài nguyên tĩnh trên phạm vi toàn cầu. Vị trí khai báo cho tài nguyên và nơi trình duyệt thực sự nhận tệp có thể khác nhau. Nhóm không tự tạo subnet hay cụm máy ảo cho website này.

## Đọc đúng số liệu

Nếu 299 trong 300 yêu cầu nhận được mã 200 và đúng nội dung, tỷ lệ đạt trong mẫu là 99,67%. Mẫu ngắn này chỉ mô tả khoảng thời gian đã quan sát. Muốn đánh giá dài hạn cần theo dõi ở nhiều thời điểm và vị trí.

Tham khảo [tổng quan Azure Static Web Apps](https://learn.microsoft.com/en-us/azure/static-web-apps/overview).
