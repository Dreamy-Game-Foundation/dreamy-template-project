# Dreamy Audio

Source version `1.1.1`; commit `be702b6f2edf7944489b494e0cf0ed4af0148e70`. Trạng thái: observed-source; chưa phải chứng nhận tương thích runtime.

## Dùng nhanh

Bản đồ API đọc từ source; xem signature tại file được dẫn trước khi gọi. Các thao tác dưới đây không thay thế hướng dẫn tích hợp hoặc bằng chứng runtime.

- [`AudioService.Initialize`](https://github.com/Dreamy-Game-Foundation/com.dreamy.audio/blob/be702b6f2edf7944489b494e0cf0ed4af0148e70/Runtime/Services/AudioService.cs)
- [`AudioService.Play`](https://github.com/Dreamy-Game-Foundation/com.dreamy.audio/blob/be702b6f2edf7944489b494e0cf0ed4af0148e70/Runtime/Services/AudioService.cs)
- [`AudioService.PlayAttached`](https://github.com/Dreamy-Game-Foundation/com.dreamy.audio/blob/be702b6f2edf7944489b494e0cf0ed4af0148e70/Runtime/Services/AudioService.cs)
- [`AudioService.IsActive`](https://github.com/Dreamy-Game-Foundation/com.dreamy.audio/blob/be702b6f2edf7944489b494e0cf0ed4af0148e70/Runtime/Services/AudioService.cs)
- [`AudioService.TryGetGain`](https://github.com/Dreamy-Game-Foundation/com.dreamy.audio/blob/be702b6f2edf7944489b494e0cf0ed4af0148e70/Runtime/Services/AudioService.cs)

**Asmdef:** `Dreamy.Audio.Editor`, `Dreamy.Audio.Runtime`, `Dreamy.Audio.Runtime.Components`.

**Dependency:** `com.unity.ugui` ≥ 2.0.0, `com.unity.modules.audio` ≥ 1.0.0, `com.unity.modules.physics` ≥ 1.0.0, `com.unity.modules.particlesystem` ≥ 1.0.0.

Cài dependency trước khi import sample. Khởi tạo tại composition root, truyền dependency xuống consumer; owner giải phóng subscription/tác vụ/handle khi kết thúc. Đọc README đầy đủ để chọn integration/sample đúng owner.

Thay đổi local chưa publish có thể khác commit liên kết; khi đó đọc source sandbox và catalog fingerprint.

[Package README](https://github.com/Dreamy-Game-Foundation/com.dreamy.audio) · [Quy trình package-first](../agents/package-first.md)
