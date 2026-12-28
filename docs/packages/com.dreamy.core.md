# Dreamy Core

Source version `1.2.0`; commit `ba844659fbc65655f21b082f89115295167f2405`. Trạng thái: observed-source; chưa phải chứng nhận tương thích runtime.

## Dùng nhanh

Bản đồ API đọc từ source; xem signature tại file được dẫn trước khi gọi. Các thao tác dưới đây không thay thế hướng dẫn tích hợp hoặc bằng chứng runtime.

- [`ServiceLocator.Register`](https://github.com/Dreamy-Game-Foundation/com.dreamy.core/blob/ba844659fbc65655f21b082f89115295167f2405/Runtime/ServiceLocator/ServiceLocator.cs)
- [`ServiceLocator.Get`](https://github.com/Dreamy-Game-Foundation/com.dreamy.core/blob/ba844659fbc65655f21b082f89115295167f2405/Runtime/ServiceLocator/ServiceLocator.cs)
- [`ServiceLocator.TryGet`](https://github.com/Dreamy-Game-Foundation/com.dreamy.core/blob/ba844659fbc65655f21b082f89115295167f2405/Runtime/ServiceLocator/ServiceLocator.cs)
- [`ServiceLocator.IsRegistered`](https://github.com/Dreamy-Game-Foundation/com.dreamy.core/blob/ba844659fbc65655f21b082f89115295167f2405/Runtime/ServiceLocator/ServiceLocator.cs)
- [`ServiceLocator.Unregister`](https://github.com/Dreamy-Game-Foundation/com.dreamy.core/blob/ba844659fbc65655f21b082f89115295167f2405/Runtime/ServiceLocator/ServiceLocator.cs)

**Asmdef:** `Dreamy.Core.Runtime`.

**Dependency:** .

Cài dependency trước khi import sample. Khởi tạo tại composition root, truyền dependency xuống consumer; owner giải phóng subscription/tác vụ/handle khi kết thúc. Đọc README đầy đủ để chọn integration/sample đúng owner.

Thay đổi local chưa publish có thể khác commit liên kết; khi đó đọc source sandbox và catalog fingerprint.

[Package README](https://github.com/Dreamy-Game-Foundation/com.dreamy.core) · [Quy trình package-first](../agents/package-first.md)
