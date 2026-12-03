# Dreamy Editor Tools

Source version `1.2.0`; commit `074aa33bd98257293d49ab860a5ca53c31649576`. Trạng thái: observed-source; chưa phải chứng nhận tương thích runtime.

## Dùng nhanh

Bản đồ API đọc từ source; xem signature tại file được dẫn trước khi gọi. Các thao tác dưới đây không thay thế hướng dẫn tích hợp hoặc bằng chứng runtime.

- [`DreamyScreenshotWindow.Open`](https://github.com/Dreamy-Game-Foundation/com.dreamy.editor-tools/blob/074aa33bd98257293d49ab860a5ca53c31649576/Editor/Capture/DreamyScreenshotWindow.cs)
- [`DreamyScreenshotWindow.CaptureQuick`](https://github.com/Dreamy-Game-Foundation/com.dreamy.editor-tools/blob/074aa33bd98257293d49ab860a5ca53c31649576/Editor/Capture/DreamyScreenshotWindow.cs)
- [`DreamyScreenshotWindow.OpenCaptureFolder`](https://github.com/Dreamy-Game-Foundation/com.dreamy.editor-tools/blob/074aa33bd98257293d49ab860a5ca53c31649576/Editor/Capture/DreamyScreenshotWindow.cs)
- [`DreamyBuildToolsWindow.Open`](https://github.com/Dreamy-Game-Foundation/com.dreamy.editor-tools/blob/074aa33bd98257293d49ab860a5ca53c31649576/Editor/Build/DreamyBuildToolsWindow.cs)
- [`DreamyBuildToolsWindow.BuildCurrentTarget`](https://github.com/Dreamy-Game-Foundation/com.dreamy.editor-tools/blob/074aa33bd98257293d49ab860a5ca53c31649576/Editor/Build/DreamyBuildToolsWindow.cs)

**Asmdef:** `Dreamy.EditorTools.Editor`.

**Dependency:** `com.unity.nuget.newtonsoft-json` ≥ 3.2.1, `com.unity.modules.screencapture` ≥ 1.0.0, `com.unity.modules.imageconversion` ≥ 1.0.0.

Cài dependency trước khi import sample. Khởi tạo tại composition root, truyền dependency xuống consumer; owner giải phóng subscription/tác vụ/handle khi kết thúc. Đọc README đầy đủ để chọn integration/sample đúng owner.

Thay đổi local chưa publish có thể khác commit liên kết; khi đó đọc source sandbox và catalog fingerprint.

[Package README](https://github.com/Dreamy-Game-Foundation/com.dreamy.editor-tools) · [Quy trình package-first](../agents/package-first.md)
