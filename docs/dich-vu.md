# IaaS, PaaS và SaaS

Với cùng một nhu cầu chia sẻ giáo trình, bộ môn có thể thuê một máy chủ, sử dụng nền tảng triển khai web hoặc đăng bài lên một ứng dụng có sẵn. Sự khác biệt quan trọng nằm ở phần việc bộ môn phải tự vận hành.

## Phân chia trách nhiệm

| Mô hình | Nhóm trực tiếp quản lý | Ví dụ |
| --- | --- | --- |
| IaaS | Hệ điều hành, bản vá, máy chủ web, mã nguồn và dữ liệu | Azure Virtual Machines |
| PaaS | Nội dung, mã nguồn, cấu hình ứng dụng và quyền truy cập | Azure Static Web Apps |
| SaaS | Tài khoản, nội dung, quyền chia sẻ và thiết lập sử dụng | Microsoft 365 |

## Chọn mô hình cho kho học liệu

CloudNote dùng một nền tảng web được quản lý để phát các tệp tĩnh. Nhóm vẫn quyết định ai có quyền sửa tài liệu, phiên bản nào được đưa lên mạng và cách xử lý liên kết hỏng. Nền tảng chịu trách nhiệm vận hành máy chủ phục vụ tệp.

## Bài tập ngắn

Phòng thực hành yêu cầu sinh viên tự cấu hình tường lửa của hệ điều hành và thay phiên bản máy chủ web. Nên dùng mô hình nào?

<details><summary>Đối chiếu đáp án</summary><p>IaaS phù hợp vì sinh viên cần quyền quản trị hệ điều hành. Với một kho Markdown chỉ cần phát tệp, PaaS giúp giảm số việc quản trị.</p></details>

Tìm hiểu tiếp về [các mô hình triển khai](mo-hinh.md).
