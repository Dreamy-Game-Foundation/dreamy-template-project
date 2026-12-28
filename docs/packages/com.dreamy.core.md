# Dreamy Core

Source version `1.3.0`; commit `61915f593a086d830d175c0d8b0650cc83d75a30`. Trạng thái: observed-source; chưa phải chứng nhận tương thích runtime.

## Dùng nhanh

Bản đồ API đọc từ source; xem signature tại file được dẫn trước khi gọi. Các thao tác dưới đây không thay thế hướng dẫn tích hợp hoặc bằng chứng runtime.

- [`ServiceLocator.Register`](https://github.com/Dreamy-Game-Foundation/com.dreamy.core/blob/61915f593a086d830d175c0d8b0650cc83d75a30/Runtime/ServiceLocator/ServiceLocator.cs)
- [`ServiceLocator.Get`](https://github.com/Dreamy-Game-Foundation/com.dreamy.core/blob/61915f593a086d830d175c0d8b0650cc83d75a30/Runtime/ServiceLocator/ServiceLocator.cs)
- [`ServiceLocator.TryGet`](https://github.com/Dreamy-Game-Foundation/com.dreamy.core/blob/61915f593a086d830d175c0d8b0650cc83d75a30/Runtime/ServiceLocator/ServiceLocator.cs)
- [`ServiceLocator.IsRegistered`](https://github.com/Dreamy-Game-Foundation/com.dreamy.core/blob/61915f593a086d830d175c0d8b0650cc83d75a30/Runtime/ServiceLocator/ServiceLocator.cs)
- [`ServiceLocator.Unregister`](https://github.com/Dreamy-Game-Foundation/com.dreamy.core/blob/61915f593a086d830d175c0d8b0650cc83d75a30/Runtime/ServiceLocator/ServiceLocator.cs)

Dùng `Dreamy.Core.Runtime` cho contract và `Dreamy.Core.UnityPooling` tại composition root. Xem [Dreamy Pool](../audio-feedback-pooling.md#pooling).

Cài dependency trước khi import sample. Khởi tạo tại composition root, truyền dependency xuống consumer; owner giải phóng subscription/tác vụ/handle khi kết thúc. Đọc README đầy đủ để chọn integration/sample đúng owner.

Thay đổi local chưa publish có thể khác commit liên kết; khi đó đọc source sandbox và catalog fingerprint.

[Package README](https://github.com/Dreamy-Game-Foundation/com.dreamy.core) · [Quy trình package-first](../agents/package-first.md)
