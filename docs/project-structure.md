# Cấu trúc project

```text
Assets/
  _Project/
    Scenes/          BootstrapScene, MainScene và scene thử nghiệm
    Scripts/
      Bootstrap/     GameInstaller, GameInit, SceneLoader, Address
      Config/        Các model config của template
      Save/          TemplateSave
      Home/          HomePanel, HomePresenter, HomeNavigator
      Demo/          Foundation Demo và luồng save/load
      Pooling/       PooledBehaviour cho Dreamy Pool
      Debugging/     Cấu hình và lệnh debug của template
    _Feature/        Sample Dreamy đã import, theo feature; provenance trong README
    Prefabs/         Panel, loading screen và prefab của project
    SpriteAtlas/     ShopOfferAtlas.spriteatlasv2
    Textures/        Texture và sprite của project
    Tests/Editor/    Regression cấu hình, save, prefab và service
    Tests/PlayMode/  Tích hợp pool, Shop, wallet và feedback
  Resources/         Config JSON và các tài nguyên nạp bằng Resources
  AddressableAssetsData/  Settings, group và schema Addressables
  Settings/          URP asset và Build Profiles
  ExternalPackages/  QuickNav Editor
  Rowlan/            Preferences của QuickNav
  Packages/          BuildReport trong Assets
  Plugins/NuGet/     DLL cục bộ do Unity MCP restore, Git bỏ qua
Packages/            Manifest và lock file
ProjectSettings/     Thiết lập Unity của project
```

Giữ code riêng của game trong `_Project`; đưa khả năng tái sử dụng vào package thích hợp. Commit `.meta` cùng asset để giữ GUID và reference scene/prefab. Không commit các thư mục cache sinh ra như `Library`, `Temp`, `Logs` hoặc `obj`.

[← Mục lục](../README.md)
