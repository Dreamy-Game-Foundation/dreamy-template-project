# Dùng package Dreamy ở game khác

Tra [catalog](catalog.json) theo capability, rồi mở trang `com.dreamy.*.md` tương ứng. Catalog ghi **source đã khảo sát**, version/commit/fingerprint; không chứng minh mọi package đã cài hoặc runtime tương thích template.

## Manifest dùng ngay

- [Foundation](manifest-presets/foundation.json): Core, Assets, Audio, DataConfig, Datasave, Feedback, Feature contracts.
- [UI](manifest-presets/ui.json): Foundation + UI và Input System.
- [Economy](manifest-presets/economy.json): UI + Economy, Settings, Shop.

Ghép object `dependencies` vào `Packages/manifest.json` hiện có, giữ dependency không liên quan; không thay toàn bộ manifest. Các URL Git đã pin commit/tag và kê third-party trực tiếp để UPM resolve được dependency closure. Game cần đúng Unity/API compatibility; không dùng số phiên bản trong đường dẫn sample để suy ra API.

Preset Git trỏ **commit nguồn đã có trước bản vá local**, không giả vờ publish các sửa đổi sandbox. UniTask được kê trực tiếp để bù dependency DataConfig cũ; Economy/Feedback được kê để import Settings/Shop sample. Template hiện dùng bản vá embedded DataConfig 1.0.2, Settings/Shop 0.3.1 và UI 1.1.0 kèm patch input. Muốn nhận các patch này trước release: copy đúng package nguồn đã kiểm tra hoặc dùng `file:` tới checkout trong máy phát triển; không commit đường dẫn máy cá nhân vào manifest chia sẻ.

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
| DataConfig | 1.0.2 local: khai UniTask 2.5.10; template vendored trong Packages |
| Settings | 0.3.1 local: khai Economy 0.8.1 vì sample dùng economy contract |
| Shop | 0.3.1 local: khai Feedback 0.4.1 vì sample có assembly reference trực tiếp |
| UI | Input System dependency/asmdef + Esc có null-check, ưu tiên input mới, legacy fallback được guard |

Chọn dependency sample bắt buộc ở package hiện tại để đường import mặc định compile được. Nếu cần giảm dependency ở tương lai, tách integration package bằng thay đổi riêng có migration; không chỉ bỏ khai báo và để sample compile lỗi.

UI hiện yêu cầu package Input System được cài; lựa chọn Legacy/New/Both vẫn được phân nhánh. Hỗ trợ không cài package Input System sẽ cần adapter assembly riêng, chưa phải contract của bản vá này.

## Scoped registry

[Hướng dẫn chuẩn bị registry](registry.md). Khi endpoint tổ chức được cấp, chuyển sang version registry bằng PR có clean-consumer verification. Không thay URL bằng endpoint giả hoặc tự publish artifact lên dịch vụ ngoài.

## Local release candidates

Các bản vá đã được commit tại sandbox và đóng tarball chỉ từ Git-tracked files. Xem [commit/version/artifact ledger](release-preparation.json). Consumer tối thiểu compile được từ bốn tarball DataConfig/Settings/Shop/UI; UI candidate là 1.2.1 và không chứa button feedback đang dở. Chưa tag/push/publish; Git presets vẫn trỏ revision upstream trước đợt vá, không trỏ commit chỉ có local.
