# Dreamy Template — hướng dẫn cho AI

## Điểm bắt đầu

- `Assets/_Project/Scripts/Bootstrap`: GameInstaller, bootstrap/scene loading, service registration và cleanup.
- `Scripts/Home`, `Config`, `Save` trong `_Project`: mẫu MVP, config và persistent state. `_Project/_Feature` giữ sample đã tùy biến; giữ provenance và bindings.
- API lấy từ source đúng revision, manifest/lock và asmdef. [Catalog](docs/packages/catalog.json) để discovery; compatibility snapshot cũ chỉ là tham khảo.
- [Chọn skill](docs/agents/task-routing.md): 12 skill mặc định, thường đọc 1–3 skill liên quan; guide chuyên biệt mở khi cần. Không đọc toàn bộ kho tài liệu cho tác vụ nhỏ.

## Luật bắt buộc

1. Tìm implementation/package `Dreamy-Game-Foundation` trước khi viết save, config, shop, daily, missions, tutorial, localization hoặc settings mới. Nếu chưa phù hợp, ghi nguồn đã tìm và phần thiếu; mạng lỗi nghĩa là chưa biết.
2. Theo base template và owner hiện có. Project giữ luật game/glue; package giữ capability reusable. Resolve tại root/owner cấp cao, truyền dependency xuống leaf.
3. MVP: View render/phát input, Presenter điều phối, Service/Model giữ business rule. Dùng installer/factory hiện có, một presenter mỗi lần mở.
4. Config tĩnh, persistent state và runtime state có owner riêng; stable ID, validation/migration theo rủi ro. Không thêm framework/abstraction chỉ vì phong cách.
5. Async, event, tween, pool và asset handle có cancellation/cleanup owner; đóng panel cache cũng kết thúc presenter và tác vụ theo lần mở.
6. Giữ `.meta` GUID, serialized binding và prefab override. Runtime không tham chiếu Editor; không sửa PackageCache hoặc ghi đè công việc khác.
7. Package fix làm tại `../dreamy-package-sandbox/LocalPackages/<package>`, kiểm Git status rồi đồng bộ đúng patch; không copy cả package đang dirty.
8. Chạy kiểm tra nhỏ nhất chứng minh thay đổi; báo pass/fail/degraded/not-run đúng bằng chứng. Không chạy batchmode vào project đang mở.

## Chi tiết theo nhu cầu

[Coding convention](docs/agents/coding-conventions.md) · [Lifecycle/async](docs/agents/lifecycle-and-async.md) · [Verification](docs/verification.md) · [Workflow](docs/agents/dreamy-workflow.md).
Không kèm runtime toolkit, harness hoặc hook; không thu transcript, gọi model nền hay tự delegate. Việc kéo dài nhiều phiên ghi checkpoint/tiến độ và kết quả mới đúng scope.
