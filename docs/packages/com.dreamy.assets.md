# Dreamy Assets

Source version `1.0.1`; commit `8785340d88041f6c06e5986818f22d9d7eb1f547`. Trạng thái: observed-source; chưa phải chứng nhận tương thích runtime.

## Dùng nhanh

Bản đồ API đọc từ source; xem signature tại file được dẫn trước khi gọi. Các thao tác dưới đây không thay thế hướng dẫn tích hợp hoặc bằng chứng runtime.

- [`AssetLoader.LoadAsync`](https://github.com/Dreamy-Game-Foundation/com.dreamy.assets/blob/8785340d88041f6c06e5986818f22d9d7eb1f547/Runtime/AssetLoader.cs)
- [`AssetLoader.RequestAsync`](https://github.com/Dreamy-Game-Foundation/com.dreamy.assets/blob/8785340d88041f6c06e5986818f22d9d7eb1f547/Runtime/AssetLoader.cs)
- [`AssetLoader.LoadResource`](https://github.com/Dreamy-Game-Foundation/com.dreamy.assets/blob/8785340d88041f6c06e5986818f22d9d7eb1f547/Runtime/AssetLoader.cs)
- [`AssetLoader.LoadSprite`](https://github.com/Dreamy-Game-Foundation/com.dreamy.assets/blob/8785340d88041f6c06e5986818f22d9d7eb1f547/Runtime/AssetLoader.cs)
- [`AssetLoader.Unload`](https://github.com/Dreamy-Game-Foundation/com.dreamy.assets/blob/8785340d88041f6c06e5986818f22d9d7eb1f547/Runtime/AssetLoader.cs)

**Asmdef:** `Dreamy.Assets.Editor`, `Dreamy.Assets.Runtime`.

**Dependency:** `com.unity.addressables` ≥ 2.7.2, `com.cysharp.unitask` ≥ 2.5.10, `com.dreamy.core` ≥ 1.1.2.

Cài dependency trước khi import sample. Khởi tạo tại composition root, truyền dependency xuống consumer; owner giải phóng subscription/tác vụ/handle khi kết thúc. Đọc README đầy đủ để chọn integration/sample đúng owner.

Thay đổi local chưa publish có thể khác commit liên kết; khi đó đọc source sandbox và catalog fingerprint.

[Package README](https://github.com/Dreamy-Game-Foundation/com.dreamy.assets) · [Quy trình package-first](../agents/package-first.md)
