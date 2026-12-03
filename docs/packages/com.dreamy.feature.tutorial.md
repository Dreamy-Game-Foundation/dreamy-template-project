# Dreamy Tutorial

Source version `0.3.0`; commit `dbf1f6ef6f0ced68d5ee4f73740662c466c7d331`. Trạng thái: observed-source; chưa phải chứng nhận tương thích runtime.

## Dùng nhanh

Bản đồ API đọc từ source; xem signature tại file được dẫn trước khi gọi. Các thao tác dưới đây không thay thế hướng dẫn tích hợp hoặc bằng chứng runtime.

- [`TutorialInstaller.RegisterConfig`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.tutorial/blob/dbf1f6ef6f0ced68d5ee4f73740662c466c7d331/Runtime/Installation/TutorialInstaller.cs)
- [`TutorialInstaller.Install`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.tutorial/blob/dbf1f6ef6f0ced68d5ee4f73740662c466c7d331/Runtime/Installation/TutorialInstaller.cs)
- [`TutorialModel.TryAcquirePresentation`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.tutorial/blob/dbf1f6ef6f0ced68d5ee4f73740662c466c7d331/Runtime/Domain/TutorialModel.cs)
- [`TutorialModel.ReleasePresentation`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.tutorial/blob/dbf1f6ef6f0ced68d5ee4f73740662c466c7d331/Runtime/Domain/TutorialModel.cs)
- [`TutorialModel.GetState`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.tutorial/blob/dbf1f6ef6f0ced68d5ee4f73740662c466c7d331/Runtime/Domain/TutorialModel.cs)

**Asmdef:** `Dreamy.Tutorial.Editor`, `Dreamy.Tutorial.Integration.Runtime`, `Dreamy.Tutorial.Runtime`.

**Dependency:** `com.dreamy.core` ≥ 1.2.0, `com.dreamy.dataconfig` ≥ 1.0.1, `com.dreamy.datasave` ≥ 1.0.1, `com.unity.nuget.newtonsoft-json` ≥ 3.2.1, `com.unity.ugui` ≥ 2.0.0, `com.unity.modules.physics` ≥ 1.0.0, `com.dreamy.ui` ≥ 1.1.0, `com.unity.modules.physics2d` ≥ 1.0.0.

Cài dependency trước khi import sample. Khởi tạo tại composition root, truyền dependency xuống consumer; owner giải phóng subscription/tác vụ/handle khi kết thúc. Đọc README đầy đủ để chọn integration/sample đúng owner.

Thay đổi local chưa publish có thể khác commit liên kết; khi đó đọc source sandbox và catalog fingerprint.

[Package README](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.tutorial) · [Quy trình package-first](../agents/package-first.md)
