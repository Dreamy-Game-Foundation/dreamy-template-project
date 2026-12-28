# Dùng package Dreamy ở game khác

Tra [catalog](catalog.json) theo capability, rồi mở trang `com.dreamy.*.md` tương ứng. Catalog ghi **source đã khảo sát**, version/commit/fingerprint; không chứng minh mọi package đã cài hoặc runtime tương thích template.

## Manifest dùng ngay

- [Foundation](manifest-presets/foundation.json): Core, Assets, Audio, DataConfig, Datasave, Feedback, Feature contracts.
- [UI](manifest-presets/ui.json): Foundation + UI và Input System.
- [Economy](manifest-presets/economy.json): UI + Economy, Settings, Shop.

Ghép object `dependencies` vào `Packages/manifest.json` hiện có, giữ dependency không liên quan; không thay toàn bộ manifest. Các URL Git đã pin commit/tag và kê third-party trực tiếp để UPM resolve được dependency closure. Game cần đúng Unity/API compatibility; không dùng số phiên bản trong đường dẫn sample để suy ra API.

**Đã chọn GitHub private + preset làm phương án phân phối; không cần registry Dreamy.** Xem [auth SSH/HTTPS, helper merge dry-run và rollback](registry.md). Helper giữ dependency khác và báo conflict/embedded shadow trước khi ghi; không tự resolve Unity hoặc thay lock. Visibility repo thực tế được ghi riêng trong hướng dẫn, không suy từ cấu hình private.

Các preset dùng cùng revision với template cho từng package Dreamy có trong bộ đó. Debugger và Editor Tools chỉ có trong template đầy đủ. Xem [phiên bản](overview.md) và [snapshot nguồn](preset-sources.json) để lấy hash chính xác. Khi chuyển từ bản template cũ, kiểm tra thay đổi local rồi dời bản embedded tương ứng ra ngoài `Packages/` trước khi mở Editor. Giữ nguyên `Assets/_Project/_Feature` và các file `.meta` của project.

## Tích hợp

1. Đọc `package.json` và asmdef Runtime của package, thêm đúng reference vào assembly consumer. Không tham chiếu Editor assembly từ Runtime.
2. Đăng ký config trước initialize/load; tạo service và install feature tại composition root sau dependency của nó.
3. Truyền service xuống presenter/controller, View chỉ render và phát input. Project sở hữu gateway/platform implementation.
4. Import sample sau khi đủ dependency. Giữ host-owned customization; không reimport đè `_Project/_Feature`.
5. Đọc signature API từ source đúng revision; quản lý cancellation/dispose/asset release ở owner.
6. Mở project sạch để UPM resolve, compile và chạy test/smoke đúng phần tích hợp. Template đầy đủ dependency không thay thế kiểm tra consumer tối thiểu.

## Dependency cần giữ

DataConfig khai báo UniTask, Settings cần Economy và Shop cần Feedback. UI 1.3.0 yêu cầu Input System. Preset thêm trực tiếp các dependency Git để consumer resolve được cả khi chưa cài các package khác của template.

## GitHub private

[Hướng dẫn Git private và preset](registry.md). Giữ scoped registry OpenUPM cho third-party/MCP; không đăng package Dreamy lên OpenUPM, không đổi license hoặc dựng registry production trong đợt này.

## Kiểm tra nguồn

[Release ledger](release-preparation.json) lưu lịch sử chuẩn bị bản vá tháng 12. [Snapshot](preset-sources.json) ghi metadata từ từng revision Git hiện dùng. Chạy `python3 Tools/check-ai-docs.py` để đối chiếu snapshot với preset, manifest và lock. Khi nâng phiên bản, kiểm tra compile riêng cho game đích.
