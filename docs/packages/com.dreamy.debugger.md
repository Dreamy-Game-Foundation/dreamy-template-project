# Dreamy Debugger

Source version `0.1.8`; commit `071a8159d1898614171cbb0c2def151dbaa8e5bb`. Trạng thái: observed-source; chưa phải chứng nhận tương thích runtime.

## Dùng nhanh

Bản đồ API đọc từ source; xem signature tại file được dẫn trước khi gọi. Các thao tác dưới đây không thay thế hướng dẫn tích hợp hoặc bằng chứng runtime.

- [`DreamyDebug.Init`](https://github.com/Dreamy-Game-Foundation/com.dreamy.debugger/blob/071a8159d1898614171cbb0c2def151dbaa8e5bb/Runtime/Imported/Presentation/Scripts/DreamyDebug.cs)
- [`DreamyDebug.GetDefaultCopyConsoleItemCallback`](https://github.com/Dreamy-Game-Foundation/com.dreamy.debugger/blob/071a8159d1898614171cbb0c2def151dbaa8e5bb/Runtime/Imported/Presentation/Scripts/DreamyDebug.cs)

**Asmdef:** `Dreamy.Debugger.Editor`, `Dreamy.Debugger.DirectQa`, `Dreamy.Debugger.Runtime`, `Dreamy.Debugger.Engine`, `Dreamy.Debugger.Foundation`, `Dreamy.Debugger.Presentation`, `Dreamy.Debugger.InputSystem`.

**Dependency:** `com.unity.ugui` ≥ 2.0.0, `com.unity.modules.imgui` ≥ 1.0.0, `com.unity.modules.jsonserialize` ≥ 1.0.0, `com.unity.modules.unitywebrequest` ≥ 1.0.0, `com.unity.modules.imageconversion` ≥ 1.0.0, `com.unity.modules.screencapture` ≥ 1.0.0, `com.unity.modules.androidjni` ≥ 1.0.0, `com.unity.modules.animation` ≥ 1.0.0, `com.unity.modules.audio` ≥ 1.0.0, `com.unity.modules.physics` ≥ 1.0.0, `com.unity.modules.physics2d` ≥ 1.0.0, `com.unity.modules.particlesystem` ≥ 1.0.0.

Cài dependency trước khi import sample. Khởi tạo tại composition root, truyền dependency xuống consumer; owner giải phóng subscription/tác vụ/handle khi kết thúc. Đọc README đầy đủ để chọn integration/sample đúng owner.

Thay đổi local chưa publish có thể khác commit liên kết; khi đó đọc source sandbox và catalog fingerprint.

[Package README](https://github.com/Dreamy-Game-Foundation/com.dreamy.debugger) · [Quy trình package-first](../agents/package-first.md)
