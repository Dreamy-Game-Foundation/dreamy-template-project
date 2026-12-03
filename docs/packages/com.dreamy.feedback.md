# Dreamy Feedback

Source version `0.4.1`; commit `02de01d1f1aec1edaf689dfae2c53b949ee70650`. Trạng thái: observed-source; chưa phải chứng nhận tương thích runtime.

## Dùng nhanh

Bản đồ API đọc từ source; xem signature tại file được dẫn trước khi gọi. Các thao tác dưới đây không thay thế hướng dẫn tích hợp hoặc bằng chứng runtime.

- [`FeedbackService.SetDatabase`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feedback/blob/02de01d1f1aec1edaf689dfae2c53b949ee70650/Runtime/Composition/FeedbackService.cs)
- [`FeedbackService.FindAsset`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feedback/blob/02de01d1f1aec1edaf689dfae2c53b949ee70650/Runtime/Composition/FeedbackService.cs)
- [`FeedbackService.Play`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feedback/blob/02de01d1f1aec1edaf689dfae2c53b949ee70650/Runtime/Composition/FeedbackService.cs)
- [`FeedbackService.StopAll`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feedback/blob/02de01d1f1aec1edaf689dfae2c53b949ee70650/Runtime/Composition/FeedbackService.cs)
- [`VfxService.SetDatabase`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feedback/blob/02de01d1f1aec1edaf689dfae2c53b949ee70650/Runtime/Vfx/VfxService.cs)

**Asmdef:** `Dreamy.Feedback.Contracts`, `Dreamy.Feedback.Editor`, `Dreamy.Feedback.Integration.Core`, `Dreamy.Feedback.Runtime`.

**Dependency:** `com.unity.ugui` ≥ 2.0.0, `com.unity.modules.particlesystem` ≥ 1.0.0, `com.cysharp.unitask` ≥ 2.5.10, `com.unity.modules.imageconversion` ≥ 1.0.0.

Cài dependency trước khi import sample. Khởi tạo tại composition root, truyền dependency xuống consumer; owner giải phóng subscription/tác vụ/handle khi kết thúc. Đọc README đầy đủ để chọn integration/sample đúng owner.

Thay đổi local chưa publish có thể khác commit liên kết; khi đó đọc source sandbox và catalog fingerprint.

[Package README](https://github.com/Dreamy-Game-Foundation/com.dreamy.feedback) · [Quy trình package-first](../agents/package-first.md)
