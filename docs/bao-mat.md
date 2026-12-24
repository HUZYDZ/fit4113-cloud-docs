# Bảo vệ tài nguyên

Một kho học liệu công khai có hai nhóm quyền khác nhau. Sinh viên cần đọc bài, còn thành viên biên soạn cần đề xuất sửa đổi. Chỉ người có trách nhiệm kiểm duyệt mới nên chấp thuận thay đổi.

## Ba vị trí cần bảo vệ

| Vị trí | Rủi ro | Cách xử lý |
| --- | --- | --- |
| Kho mã | Đẩy nhầm mật khẩu | Kiểm tra thay đổi trước khi commit và thu hồi khóa bị lộ. |
| Nhánh chính | Bỏ qua kiểm duyệt | Bắt buộc Pull Request, kiểm tra tự động và một người duyệt độc lập. |
| Triển khai | Người lạ chạy mã với bí mật Azure | Giới hạn quyền workflow và tách bước dựng khỏi bước có bí mật. |

## Kiểm tra bản xem trước

Một địa chỉ khó đoán vẫn có thể được chia sẻ. Không đưa danh sách sinh viên, điểm thi hoặc thông tin truy cập vào bản nháp công khai. Nếu cần nội dung riêng tư, hãy cấu hình xác thực và kiểm tra cả tệp tải xuống lẫn chỉ mục tìm kiếm.

## Khi một khóa bị lộ

Thu hồi hoặc thay khóa ngay. Cập nhật bí mật ở nơi triển khai, kiểm tra nhật ký sử dụng và xử lý lịch sử kho theo quy trình của nhóm. Chỉ xóa dòng chứa khóa ở commit mới nhất vẫn để lại dữ liệu trong phiên bản cũ.

Tham khảo [quản lý mã triển khai](https://learn.microsoft.com/en-us/azure/static-web-apps/deployment-token-management).
