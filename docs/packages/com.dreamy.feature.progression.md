# Dreamy Progression

Source version `0.2.1`; commit `5a76a7c887ca4a635ab27ee43ea5ba4c105fbff7`. Trạng thái: observed-source; chưa phải chứng nhận tương thích runtime.

## Dùng nhanh

Bản đồ API đọc từ source; xem signature tại file được dẫn trước khi gọi. Các thao tác dưới đây không thay thế hướng dẫn tích hợp hoặc bằng chứng runtime.

- [`ProgressionInstaller.RegisterConfig`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.progression/blob/5a76a7c887ca4a635ab27ee43ea5ba4c105fbff7/Runtime/Installation/ProgressionInstaller.cs)
- [`ProgressionInstaller.Install`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.progression/blob/5a76a7c887ca4a635ab27ee43ea5ba4c105fbff7/Runtime/Installation/ProgressionInstaller.cs)
- [`ProgressionModel.GetState`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.progression/blob/5a76a7c887ca4a635ab27ee43ea5ba4c105fbff7/Runtime/Domain/ProgressionModel.cs)
- [`ProgressionModel.AdvanceNext`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.progression/blob/5a76a7c887ca4a635ab27ee43ea5ba4c105fbff7/Runtime/Domain/ProgressionModel.cs)
- [`ProgressionModel.GrantExperience`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.progression/blob/5a76a7c887ca4a635ab27ee43ea5ba4c105fbff7/Runtime/Domain/ProgressionModel.cs)

**Asmdef:** `Dreamy.Progression.Runtime`.

**Dependency:** `com.dreamy.core` ≥ 1.1.2, `com.dreamy.dataconfig` ≥ 0.2.0, `com.dreamy.datasave` ≥ 0.2.0, `com.dreamy.feature.economy` ≥ 0.5.0, `com.unity.nuget.newtonsoft-json` ≥ 3.2.1, `com.dreamy.ui` ≥ 0.2.0, `com.cysharp.unitask` ≥ 2.5.10.

Cài dependency trước khi import sample. Khởi tạo tại composition root, truyền dependency xuống consumer; owner giải phóng subscription/tác vụ/handle khi kết thúc. Đọc README đầy đủ để chọn integration/sample đúng owner.

Thay đổi local chưa publish có thể khác commit liên kết; khi đó đọc source sandbox và catalog fingerprint.

[Package README](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.progression) · [Quy trình package-first](../agents/package-first.md)
