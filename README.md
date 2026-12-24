# CloudNote · FIT4113

[![Kiểm tra tài liệu](https://github.com/HUZYDZ/fit4113-cloud-docs/actions/workflows/docs.yml/badge.svg?branch=main)](https://github.com/HUZYDZ/fit4113-cloud-docs/actions/workflows/docs.yml)

**Đề tài 5. Triển khai trang tài liệu học tập với quy trình build tự động và môi trường kiểm duyệt trước khi xuất bản.**

Kho gồm 12 bài tiếng Việt, 3 chương và 8 câu tự luyện. Người đọc có thể tìm kiếm không dấu bằng Ctrl K, lưu bài, đọc tiếp và đổi giao diện sáng tối. Trình duyệt lưu lựa chọn trên thiết bị. Các bài học nằm trong `docs/`, mẫu trang nằm trong `theme/`.

## 1. Chạy trên máy

Dùng Python 3.12, Git và Node.js để kiểm tra cú pháp JavaScript. Từ thư mục gốc, chạy trong PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m mkdocs build --strict
.\.venv\Scripts\python.exe -m http.server 8000 --bind 127.0.0.1 --directory site
```

Mở http://127.0.0.1:8000/ để dùng đầy đủ tính năng. Cũng có thể mở trực tiếp `site/index.html` sau khi dựng. Chế độ tệp cục bộ có thể giới hạn lưu tiến độ giữa các trang. Khi viết bài, dùng `python -m mkdocs serve` từ môi trường ảo.

## 2. Kiểm tra như GitHub Actions

Dùng Python trong môi trường ảo đã kích hoạt, hoặc thay `python` bằng đường dẫn đến tệp thực thi như trên.

```bash
python scripts/spell.py
python -m mkdocs build --strict
python scripts/check.py
node --check docs/assets/app.js
python scripts/regression.py
```

Bộ kiểm tra tải từ điển tiếng Việt của LibreOffice ở lần chạy đầu, xác minh SHA-256 và lưu trong `.cache/`. Kiểm tra theo âm tiết có thể bỏ sót lỗi dùng nhầm từ có nghĩa. Chỉ thêm thuật ngữ đã kiểm tra vào `scripts/terms.txt`. Bộ kiểm tra liên kết duyệt tệp cục bộ, ảnh và đích có dấu #. Kiểm tra liên kết ngoài bằng trình duyệt khi duyệt bài. Các phép thử gây lỗi chỉ thay đổi bản sao tạm.

## 3. Nối Azure Static Web Apps

![Sơ đồ kiến trúc](docs/assets/kien-truc.svg)

1. Vào [Azure Portal](https://portal.azure.com/), kiểm tra **Azure for Students** đang hoạt động, chọn đúng thư mục. Tạo nhóm riêng `rg-fit4113-docs`. Đặt cảnh báo ngân sách theo hướng dẫn của lớp nếu thuê bao hỗ trợ.
2. Trong **Static Web Apps**, tạo `swa-fit4113-cloudnote` ở gói **Free** với nguồn **Other** để dùng workflow có sẵn. Kiểm tra lại gói trước khi tạo. Nếu không có gói Free hoặc thuê bao sinh viên, dừng ở bước này.
3. Dùng **Manage deployment token**. Đặt giá trị vào kho GitHub tại **Settings → Secrets and variables → Actions → Secrets → New repository secret**, tên `AZURE_STATIC_WEB_APPS_API_TOKEN`. Không đưa mã vào tệp, ảnh chụp, chat hoặc nhật ký. Nếu Azure đã kết nối sẵn và tạo secret với tên khác, ghi đúng **tên** vào biến `SWA_SECRET_NAME` và chỉ giữ một workflow triển khai.
4. Ở thẻ **Variables** tạo biến `AZURE_READY` có giá trị `true`. Trong [Actions](https://github.com/HUZYDZ/fit4113-cloud-docs/actions/workflows/docs.yml), chọn **Run workflow** trên `main`. Khi biến chưa bật, workflow chỉ kiểm tra và đóng gói. Kết quả màu xanh của bước kiểm tra chưa chứng minh đã phát hành.
5. Mở URL từ phần tóm tắt **Azure deploy**, so sánh với địa chỉ ở **Overview** trên Azure. Kiểm tra HTTPS, bài học, tìm kiếm và trang 404. Lưu URL làm mốc để so sánh với bản xem trước.

MkDocs dựng thư mục `site/` trước. Tác vụ Azure dùng `app_location: site`, `output_location: ""`, `skip_app_build: true`, `production_branch: main`. Nhánh `staging` tùy chọn có địa chỉ kiểm thử riêng khi được đẩy lên sau khi kết nối. Chỉ tạo nếu còn hạn mức môi trường.

## 4. Bảo vệ nhánh và diễn tập kiểm duyệt

![Sơ đồ quy trình](docs/assets/quy-trinh.svg)

- Trong **Settings → Branches**, bảo vệ `main` bằng Pull Request, ít nhất một phê duyệt độc lập, hủy duyệt cũ khi có commit mới và bắt buộc **Verify docs**. Không cho bỏ qua quy tắc. Sau khi Azure hoạt động, yêu cầu thêm **Azure deploy** và kiểm tra URL xem trước trước khi duyệt.
- Dùng hai tài khoản thành viên có quyền phù hợp. Chỉ cấp quyền ghi cho người tin cậy vì họ có thể sửa workflow. Không chạy mã từ fork với bí mật. Workflow này chỉ tạo bản xem trước cho nhánh trong cùng kho.
- Người viết thực hiện các lệnh sau, sửa bài nhập môn để thay cụm “Tuần thi” bằng “Kỳ kiểm tra” sau lệnh tạo nhánh.

```bash
git switch main
git pull --ff-only
git switch -c docs/vi-du-ky-thi
git add docs/nhap-mon.md
git commit -m "Bổ sung tình huống kỳ kiểm tra"
git push -u origin docs/vi-du-ky-thi
```

- Mở Pull Request tới `main`. Người duyệt so sánh bài nhập môn tại **hai URL**. Trang chính phải còn “Tuần thi”, bản xem trước phải có “Kỳ kiểm tra”. Nếu có lỗi, chọn **Request changes**. Sau khi tác giả sửa và kiểm tra lại, người khác chọn **Approve** và nhóm gộp PR.
- Khi PR đóng, tác vụ **Close PR preview** yêu cầu xóa môi trường tạm. Lần đẩy mới trên `main` kiểm tra lại và phát hành bản chính. Đối chiếu commit và địa chỉ trang trong **Environments**.

## 5. Đo thời điểm chuyển phiên bản

Khi phát hành nguyên tử, dịch vụ tiếp tục trả bản đang chạy trong lúc chuẩn bị bộ tệp mới. Việc chuyển sang bản mới diễn ra khi nội dung sẵn sàng. Bộ nhớ đệm của trình duyệt vẫn có thể làm chậm việc nhìn thấy thay đổi. Hãy lấy mẫu từ trước lúc gộp tới sau khi phiên bản mới xuất hiện. Dùng URL thực của bài nhập môn trên trang chính.

```bash
python scripts/probe.py "https://TEN-MIEN-AZURE/nhap-mon.html" "Tuần thi" "Kỳ kiểm tra" --samples 180 --interval 2 --out lan-1.csv
```

Mỗi dòng ghi giờ UTC, mã HTTP, phiên bản và thời gian phản hồi. Cần bắt được cả hai phiên bản, không có lỗi và không có mẫu không xác định. Một lần đo không chứng minh mức sẵn sàng tuyệt đối. Nếu cần quay lại, mở Pull Request hoàn nguyên commit có lỗi.

## 6. Minh chứng cần giữ

Chụp trang chính, trang xem trước, hai kết quả kiểm tra trước và sau khi sửa lỗi, quy tắc bảo vệ nhánh, lượt duyệt, commit gộp, lịch sử triển khai, CSV và Cost Analysis đúng phạm vi. Giữ ảnh tài khoản theo yêu cầu của lớp trong tài liệu nộp riêng. Không tải thông tin cá nhân hoặc khóa lên kho công khai. Sau khi bảo vệ, kiểm tra tài nguyên trong nhóm rồi mới dọn tài nguyên của bài.

Sơ đồ có thể mở và sửa bằng diagrams.net trong thư mục [diagrams](diagrams/). Biểu tượng dịch vụ từ [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/icons/). Phông chữ Be Vietnam Pro đi kèm [giấy phép OFL](docs/assets/LICENSE).

## Nguồn kỹ thuật

- [Microsoft Learn về cấu hình dựng](https://learn.microsoft.com/en-us/azure/static-web-apps/build-configuration), [bản xem trước](https://learn.microsoft.com/en-us/azure/static-web-apps/preview-environments) và [môi trường theo nhánh](https://learn.microsoft.com/en-us/azure/static-web-apps/branch-environments).
- [Giải thích cách Azure chuyển phiên bản](https://learn.microsoft.com/en-us/answers/questions/625770/can-you-shed-some-light-on-enviroments-swap-in-azu) và [giới hạn gói](https://learn.microsoft.com/en-us/azure/static-web-apps/quotas).
- [GitHub Docs về bảo vệ nhánh](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches), [MkDocs](https://www.mkdocs.org/user-guide/configuration/) và [từ điển tiếng Việt](https://github.com/LibreOffice/dictionaries/tree/79195b017e6d70151337856c59e7d13d311d6630/vi).
