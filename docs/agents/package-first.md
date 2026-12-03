# Tìm package Dreamy trước khi viết feature

1. Tìm implementation/owner trong template và package đã cài bằng `rg`.
2. Tra [catalog](../packages/catalog.json) theo capability. Catalog ghi source/version/commit và trạng thái, không phải bằng chứng runtime.
3. Chưa tìm thấy: tra catalog và repo organization `Dreamy-Game-Foundation` bằng quyền GitHub hiện có. Dreamy dùng Git + manifest preset, không cần registry riêng; registry third-party vẫn theo cấu hình project. Chưa truy cập được nguồn ghi `unknown`.
4. Đối chiếu `package.json`, lock, asmdef, source API, compatibility catalog trong toolkit và test/sample tại đúng commit. Drift phải được nêu rõ; ưu tiên source hiện tại, không bịa signature từ skill cũ.
5. Dùng package + project glue. Nếu thiếu: tìm extension point, adapter hoặc bản vá upstream trước khi tạo hệ thống thay thế.
6. Chỉ viết mới khi có khoảng trống đã xác định. Ghi trong task/PR: nguồn đã tìm, capability thiếu, lý do, owner và cách verification. Không cần xin phép lại cho quyết định thông thường trong phạm vi task đã giao.

Save → Datasave; typed JSON → DataConfig; shop/settings/daily/missions/tutorial/localization → package đã xác minh trong catalog. Một skill tên feature không đồng nghĩa package đã cài, tương thích hoặc đã chạy thành công.

Package fixes thực hiện trong sandbox theo AGENTS; không sửa cache. Package thay đổi phải có diff, dependency, consumer verification và release status; patch local chưa publish thì ghi rõ.

[Quickstart](../packages/quickstart.md) · [Convention](coding-conventions.md)
