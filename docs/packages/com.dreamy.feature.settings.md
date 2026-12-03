# Dreamy Settings

Source version `0.3.1`; commit `4eeb5cbe2a46474b13c5cac1cc6bce3e956c5fc2`. Trạng thái: observed-source; chưa phải chứng nhận tương thích runtime.

## Dùng nhanh

Bản đồ API đọc từ source; xem signature tại file được dẫn trước khi gọi. Các thao tác dưới đây không thay thế hướng dẫn tích hợp hoặc bằng chứng runtime.

- [`SettingsInstaller.Install`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.settings/blob/4eeb5cbe2a46474b13c5cac1cc6bce3e956c5fc2/Runtime/Installation/SettingsInstaller.cs)
- [`SettingsModel.GetLanguageState`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.settings/blob/4eeb5cbe2a46474b13c5cac1cc6bce3e956c5fc2/Runtime/Domain/SettingsModel.cs)
- [`SettingsModel.SetLanguageAsync`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.settings/blob/4eeb5cbe2a46474b13c5cac1cc6bce3e956c5fc2/Runtime/Domain/SettingsModel.cs)
- [`SettingsModel.GetState`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.settings/blob/4eeb5cbe2a46474b13c5cac1cc6bce3e956c5fc2/Runtime/Domain/SettingsModel.cs)
- [`SettingsModel.SetMusicVolume`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.settings/blob/4eeb5cbe2a46474b13c5cac1cc6bce3e956c5fc2/Runtime/Domain/SettingsModel.cs)

**Asmdef:** `Dreamy.Settings.Runtime`.

**Dependency:** `com.dreamy.core` ≥ 1.1.2, `com.dreamy.audio` ≥ 0.1.0, `com.cysharp.unitask` ≥ 2.5.10, `com.dreamy.feature` ≥ 0.1.0, `com.dreamy.ui` ≥ 0.2.0, `com.dreamy.feature.economy` ≥ 0.8.1.

Cài dependency trước khi import sample. Khởi tạo tại composition root, truyền dependency xuống consumer; owner giải phóng subscription/tác vụ/handle khi kết thúc. Đọc README đầy đủ để chọn integration/sample đúng owner.

Thay đổi local chưa publish có thể khác commit liên kết; khi đó đọc source sandbox và catalog fingerprint.

[Package README](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.settings) · [Quy trình package-first](../agents/package-first.md)
