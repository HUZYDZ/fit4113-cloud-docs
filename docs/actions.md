# Kiểm tra với GitHub Actions

Một thay đổi nhỏ trong tên tệp có thể làm hỏng nhiều bài khác. GitHub Actions cho phép nhóm chạy cùng một bộ kiểm tra mỗi lần đẩy mã hoặc cập nhật Pull Request.

## Quy trình kiểm tra

![Luồng kiểm tra từ commit, duyệt bản xem trước đến xuất bản](assets/quy-trinh.svg)

1. Lấy mã nguồn và cài các gói Python theo phiên bản quy định.
2. Đối chiếu từ trong Markdown với từ điển tiếng Việt và danh sách thuật ngữ của môn học.
3. Chạy MkDocs ở chế độ nghiêm ngặt để phát hiện cảnh báo.
4. Đọc HTML đầu ra, kiểm tra liên kết, mã mục, ảnh và số bài trong chỉ mục.
5. Chỉ chuyển gói tệp đạt kiểm tra sang bước triển khai.

## Đọc nhật ký lỗi

Trong thẻ **Actions**, mở lần chạy trùng với commit đang sửa. Tìm bước đầu tiên báo lỗi, đọc tên tệp và nguyên nhân. Một tác vụ bị bỏ qua vì bước trước thất bại có thể hoàn toàn bình thường.

## Thực hành

Tạo một nhánh và cố ý viết sai từ “triển khai”. Sau khi thấy kiểm tra thất bại, sửa từ đó rồi đẩy tiếp lên cùng nhánh. So sánh hai lần chạy trước khi yêu cầu người khác duyệt.

Tiếp tục với [cách duyệt bản xem trước](preview.md).
