# Soạn tài liệu với MkDocs

Mỗi bài là một tệp Markdown trong thư mục `docs/`. Giao diện dùng chung được đặt trong `theme/`. Người viết có thể tập trung vào nội dung mà không phải sửa từng trang HTML.

## Chạy thử trên máy

Tại thư mục gốc của kho, dùng Python 3.12 và chạy lần lượt các lệnh sau trong một môi trường ảo.

```bash
python -m pip install -r requirements.txt
python -m mkdocs serve
```

Mở `http://127.0.0.1:8000/`. Mỗi khi lưu tệp, MkDocs dựng lại tài liệu. Nếu trình duyệt không tự cập nhật, hãy tải lại trang.

## Thêm bài học

1. Tạo tệp Markdown có tên ngắn, không dấu, viết một tiêu đề cấp một và các mục cấp hai.
2. Đặt ảnh trong `docs/assets/`, thêm mô tả thay thế và tạo liên kết tương đối đến bài liên quan.
3. Đưa bài vào nhóm tương ứng trong `nav` của `mkdocs.yml`.
4. Chạy `python -m mkdocs build --strict` và kiểm tra thư mục `site/`.

## Thử sửa lỗi

Thay đích của một liên kết nội bộ bằng tên tệp không tồn tại. Chạy lại lệnh dựng và đọc cảnh báo. Khôi phục đường dẫn rồi dựng lại trước khi gửi thay đổi.

Đọc thêm [cấu hình MkDocs](https://www.mkdocs.org/user-guide/configuration/).
