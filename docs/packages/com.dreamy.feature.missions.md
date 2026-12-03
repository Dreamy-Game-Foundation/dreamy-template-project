# Dreamy Missions

Source version `0.4.0`; commit `9d146b0c955242ed816137f63c267aa1d1d7c7e1`. Trạng thái: observed-source; chưa phải chứng nhận tương thích runtime.

## Dùng nhanh

Bản đồ API đọc từ source; xem signature tại file được dẫn trước khi gọi. Các thao tác dưới đây không thay thế hướng dẫn tích hợp hoặc bằng chứng runtime.

- [`MissionInstaller.RegisterConfig`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.missions/blob/9d146b0c955242ed816137f63c267aa1d1d7c7e1/Runtime/Installation/MissionInstaller.cs)
- [`MissionInstaller.Install`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.missions/blob/9d146b0c955242ed816137f63c267aa1d1d7c7e1/Runtime/Installation/MissionInstaller.cs)
- [`MissionModel.GetState`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.missions/blob/9d146b0c955242ed816137f63c267aa1d1d7c7e1/Runtime/Domain/MissionModel.cs)
- [`MissionModel.Refresh`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.missions/blob/9d146b0c955242ed816137f63c267aa1d1d7c7e1/Runtime/Domain/MissionModel.cs)
- [`MissionModel.Reroll`](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.missions/blob/9d146b0c955242ed816137f63c267aa1d1d7c7e1/Runtime/Domain/MissionModel.cs)

**Asmdef:** `Dreamy.Missions.RewardPresentation`, `Dreamy.Missions.Runtime`.

**Dependency:** `com.dreamy.core` ≥ 1.1.2, `com.dreamy.feature` ≥ 0.2.0, `com.dreamy.dataconfig` ≥ 0.2.0, `com.dreamy.datasave` ≥ 0.2.0, `com.dreamy.feature.economy` ≥ 0.7.0, `com.unity.nuget.newtonsoft-json` ≥ 3.2.1, `com.cysharp.unitask` ≥ 2.5.10.

Cài dependency trước khi import sample. Khởi tạo tại composition root, truyền dependency xuống consumer; owner giải phóng subscription/tác vụ/handle khi kết thúc. Đọc README đầy đủ để chọn integration/sample đúng owner.

Thay đổi local chưa publish có thể khác commit liên kết; khi đó đọc source sandbox và catalog fingerprint.

[Package README](https://github.com/Dreamy-Game-Foundation/com.dreamy.feature.missions) · [Quy trình package-first](../agents/package-first.md)
