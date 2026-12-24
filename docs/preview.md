# Duyệt bản xem trước

Pull Request là đề nghị gộp thay đổi từ một nhánh vào nhánh khác. Trong quy trình kiểm duyệt này, mỗi đề nghị nội bộ hướng tới `main` có thể tạo một bản xem trước riêng trên Azure để người duyệt kiểm tra.

## Người viết tạo thay đổi

```bash
git switch -c docs/bo-sung-vi-du
git add docs/nhap-mon.md
git commit -m "Bổ sung ví dụ học trực tuyến"
git push -u origin docs/bo-sung-vi-du
```

Hãy sửa và lưu bài nhập môn sau lệnh đầu tiên. Mở Pull Request trên GitHub, ghi rõ phần vừa sửa và cách kiểm tra.

## Người duyệt kiểm tra

Mở URL bản xem trước trong phần tóm tắt của GitHub Actions. Đặt cạnh URL trang chính, tìm cụm từ mới rồi kiểm tra mục lục, hình ảnh và bố cục trên điện thoại. Nếu nội dung sai, chọn **Request changes** và mô tả cụ thể lỗi cần sửa.

## Khi được chấp thuận

Một thành viên khác có quyền phù hợp chọn **Approve**. Sau khi các điều kiện bảo vệ nhánh đều đạt, nhóm gộp thay đổi. Lần chạy trên `main` phát hành bản mới. Khi đề nghị đóng, workflow yêu cầu Azure dọn bản xem trước.

Tham khảo [môi trường xem trước của Azure](https://learn.microsoft.com/en-us/azure/static-web-apps/preview-environments) và [bảo vệ nhánh trên GitHub](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches).
