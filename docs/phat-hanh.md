# Cập nhật và khôi phục

Nếu thay từng tệp trên một website đang chạy, người đọc có thể nhận HTML mới khi ảnh hoặc mã JavaScript mới chưa sẵn sàng. Triển khai nguyên tử giúp giảm rủi ro này bằng cách chuyển sang bộ nội dung mới khi nó đã sẵn sàng phục vụ.

## Từ bản cũ sang bản mới

Trong lúc phiên bản mới được dựng và tải lên, trang chính vẫn phục vụ bản đang có. Một bản dựng lỗi bị chặn trước khi tải lên. Sau khi Azure hoàn tất triển khai, trình duyệt có thể còn giữ tệp cũ, nên cần xem xét cả bộ nhớ đệm khi kiểm tra.

## Đo thay vì phỏng đoán

1. Chọn một cụm từ sẽ đổi trong bài học. Ghi nhận phiên bản cũ trước khi gộp.
2. Chạy công cụ `scripts/probe.py` trong kho đối với URL bài học trên trang chính.
3. Gộp thay đổi trong khi công cụ đang chạy. Tiếp tục đến khi đọc được nội dung mới.
4. Kiểm tra số mẫu, mã HTTP, độ trễ và số lần không nhận diện được phiên bản.

Nếu toàn bộ mẫu đều đạt, kết luận chính xác là chưa ghi nhận lỗi trong khoảng đo. Phép lấy mẫu có thể bỏ qua lỗi giữa hai lần gửi yêu cầu.

## Khôi phục khi bài viết sai

Tạo nhánh mới, dùng Git để hoàn nguyên thay đổi gây lỗi, rồi mở Pull Request. Kiểm tra bản xem trước và nhờ người khác duyệt lại. Giữ lịch sử để nhóm truy ra nguyên nhân.

Tham khảo [giải thích của Microsoft về cách chuyển bản phát hành](https://learn.microsoft.com/en-us/answers/questions/625770/can-you-shed-some-light-on-enviroments-swap-in-azu).
