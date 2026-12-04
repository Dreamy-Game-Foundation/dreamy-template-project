# Dùng package Dreamy ở game khác

Tra [catalog](catalog.json) theo capability, rồi mở trang `com.dreamy.*.md` tương ứng. Catalog ghi **source đã khảo sát**, version/commit/fingerprint; không chứng minh mọi package đã cài hoặc runtime tương thích template.

## Manifest dùng ngay

- [Foundation](manifest-presets/foundation.json): Core, Assets, Audio, DataConfig, Datasave, Feedback, Feature contracts.
- [UI](manifest-presets/ui.json): Foundation + UI và Input System.
- [Economy](manifest-presets/economy.json): UI + Economy, Settings, Shop.

Ghép object `dependencies` vào `Packages/manifest.json` hiện có, giữ dependency không liên quan; không thay toàn bộ manifest. Các URL Git đã pin commit/tag và kê third-party trực tiếp để UPM resolve được dependency closure. Game cần đúng Unity/API compatibility; không dùng số phiên bản trong đường dẫn sample để suy ra API.

**Đã chọn GitHub private + preset làm phương án phân phối; không cần registry Dreamy.** Xem [auth SSH/HTTPS, helper merge dry-run và rollback](registry.md). Helper giữ dependency khác và báo conflict/embedded shadow trước khi ghi; không tự resolve Unity hoặc thay lock. Visibility repo thực tế được ghi riêng trong hướng dẫn, không suy từ cấu hình private.

Preset Git đã cập nhật bốn bản vá DataConfig 1.0.2, UI 1.2.1 và Settings/Shop 0.3.1 bằng **commit đã có trên main của repo package**, không dùng hash chỉ tồn tại local. Xem [commit ledger](release-preparation.json); các hash đã kiểm consumer, chưa tạo Git tag release. Preset kê trực tiếp UniTask/Economy/Feedback và dependency Git bắc cầu để UPM resolve đầy đủ. Template vẫn giữ embedded UI 1.1.0 + patch input có chủ đích; không tự thay bằng UI 1.2.1 để tránh kéo thêm hành vi ngoài scope.

## Tích hợp

1. Đọc `package.json` và asmdef Runtime của package, thêm đúng reference vào assembly consumer. Không tham chiếu Editor assembly từ Runtime.
2. Đăng ký config trước initialize/load; tạo service và install feature tại composition root sau dependency của nó.
3. Truyền service xuống presenter/controller, View chỉ render và phát input. Project sở hữu gateway/platform implementation.
4. Import sample sau khi đủ dependency. Giữ host-owned customization; không reimport đè `_Project/_Feature`.
5. Đọc signature API từ source đúng revision; quản lý cancellation/dispose/asset release ở owner.
6. Mở project sạch để UPM resolve, compile và chạy test/smoke đúng phần tích hợp. Template đầy đủ dependency không thay thế kiểm tra consumer tối thiểu.

## Bản vá đang có trong sandbox

| Package | Delta |
| --- | --- |
| DataConfig | 1.0.2 trên main: khai UniTask 2.5.10; template vendored trong Packages |
| Settings | 0.3.1 trên main: khai Economy 0.8.1 vì sample dùng economy contract |
| Shop | 0.3.1 trên main: khai Feedback 0.4.1 vì sample có assembly reference trực tiếp |
| UI | 1.2.1 trên main: Input System dependency/asmdef + Esc có null-check, ưu tiên input mới, legacy fallback được guard |

Chọn dependency sample bắt buộc ở package hiện tại để đường import mặc định compile được. Nếu cần giảm dependency ở tương lai, tách integration package bằng thay đổi riêng có migration; không chỉ bỏ khai báo và để sample compile lỗi.

UI hiện yêu cầu package Input System được cài; lựa chọn Legacy/New/Both vẫn được phân nhánh. Hỗ trợ không cài package Input System sẽ cần adapter assembly riêng, chưa phải contract của bản vá này.

## GitHub private

[Hướng dẫn Git private và preset](registry.md). Giữ scoped registry OpenUPM cho third-party/MCP; không đăng package Dreamy lên OpenUPM, không đổi license hoặc dựng registry production trong đợt này.

## Source trên main

Các bản vá đã được commit tại sandbox và đóng tarball chỉ từ Git-tracked files. Xem [commit/version/artifact ledger](release-preparation.json). Consumer tối thiểu đã compile từ bốn tarball DataConfig/Settings/Shop/UI và kiểm qua Git consumer. Ngày 2026-12-04 đã push thẳng main theo yêu cầu, không force-push hoặc tạo/thay tag. UI 1.2.1 được push không chứa button feedback đang dở; preset tiếp tục pin đúng các hash đã kiểm. PR cũ được giữ làm lịch sử, không phải bước cài đặt hoặc gate phát hành mới.

[Pinned-source snapshot](preset-sources.json) ghi metadata đúng revision của từng Git dependency trong preset. Check docs kiểm closure/pin dựa trên snapshot này, tách khỏi catalog discovery có thể quan sát revision khác. Snapshot/static pass không thay thế Unity compile, kiểm quyền repo private hoặc xác nhận runtime của mọi feature trong catalog.
