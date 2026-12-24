# Website tĩnh trên Azure

MkDocs chuyển bài học Markdown thành một bộ tệp có thể phát trực tiếp qua HTTPS. Azure Static Web Apps lưu bản đã dựng và phân phối đến trình duyệt.

## Ba thành phần

![Sơ đồ kiến trúc từ kho Markdown đến trình duyệt sinh viên](assets/kien-truc.svg)

- GitHub lưu bài viết, hình ảnh và lịch sử sửa đổi.
- GitHub Actions kiểm tra nội dung và dựng thư mục `site/`.
- Azure Static Web Apps tiếp nhận bản đã dựng và cấp địa chỉ truy cập.

## Tạo tài nguyên thực hành

Trong Azure Portal, chọn **Static Web Apps**, bấm **Create** và kiểm tra thuê bao sinh viên. Chọn nhóm tài nguyên riêng, tên ứng dụng và gói **Free**. Với quy trình đã có sẵn trong kho này, có thể chọn nguồn **Other** rồi liên kết bằng bí mật triển khai của GitHub Actions.

## Cấu hình bản đã dựng

Workflow chạy MkDocs trước khi gọi tác vụ triển khai. Vì vậy `app_location` trỏ đến `site`, `skip_app_build` là `true` và `output_location` để trống. Đặt sai đường dẫn có thể khiến Azure không tìm thấy `index.html`.

## Xác nhận hoạt động

Mở địa chỉ mặc định bằng cửa sổ riêng tư, truy cập một bài từ mục lục và tải lại trang đó. Kiểm tra cả tìm kiếm tiếng Việt để chắc chắn tệp chỉ mục được phát cùng HTML.

Tham khảo [cấu hình build chính thức](https://learn.microsoft.com/en-us/azure/static-web-apps/build-configuration).
