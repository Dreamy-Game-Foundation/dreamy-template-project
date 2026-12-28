# Dreamy Template Project

Template Unity **6000.4.12f1** dùng Dreamy packages; project glue nằm trong `Assets/_Project`.

[Dreamy Pool](docs/audio-feedback-pooling.md#pooling) là backend mặc định từ Core `v1.3.0`. GameInstaller quản lý vòng đời của pool.

## Chạy nhanh

1. Clone repository và mở bằng đúng phiên bản Unity trong `ProjectSettings/ProjectVersion.txt`.
2. Đợi UPM resolve, mở `Assets/_Project/Scenes/BootstrapScene.unity`, rồi Play.
3. Đọc [cài đặt](docs/getting-started.md) nếu thiếu package/tool hoặc cần chuyển sang game mới.

## Dành cho AI

Bắt đầu từ [AGENTS.md](AGENTS.md), dùng [workflow](docs/agents/dreamy-workflow.md) và chỉ đọc tài liệu theo tác vụ. Claude dùng [CLAUDE.md](CLAUDE.md). Luôn [tìm package Dreamy trước khi viết feature mới](docs/agents/package-first.md).

## Tài liệu

| Chủ đề | Đường dẫn |
| --- | --- |
| Đánh giá template và checklist cho game mới | [Kết quả kiểm tra 28/12/2026](docs/template-readiness.md) |
| Cấu trúc và owner | [Project structure](docs/project-structure.md) |
| Bootstrap, service, DI | [Bootstrap](docs/bootstrap.md) |
| Config, save, wallet/economy | [Dữ liệu](docs/config-save-economy.md) |
| UI, MVP, panel/presenter | [UI](docs/ui.md) |
| Async và cancellation | [UniTask](docs/async-lifecycle.md) |
| Asset loading / release | [Addressables](docs/addressables.md) |
| Sprite Atlas | [Atlas](docs/sprite-atlas.md) |
| Assembly boundary | [Asmdef](docs/assemblies.md) |
| Audio, feedback, pool | [Presentation services](docs/audio-feedback-pooling.md) |
| Package đang dùng | [Overview](docs/packages/overview.md) |
| Mang package sang game khác | [Quickstart và manifest presets](docs/packages/quickstart.md) |
| Coding convention | [Convention](docs/agents/coding-conventions.md) |
| 12 skill, 4 agent và guide tùy chọn | [Task routing](docs/agents/task-routing.md) |
| Claude/Codex và MCP | [AI setup](docs/agents/ai-setup.md) |
| Màn dọc/ngang | [Orientation](docs/ui-orientation.md) |
| Build | [Build](docs/build-and-verification.md) |
| Kiểm tra và lỗi thường gặp | [Verification](docs/verification.md) |
| Tài liệu/code tham chiếu | [References](docs/references.md) |
| Kế hoạch và tiến độ | [AI-ready template](docs/plans/2026-12-03-ai-ready-template.vi.md) |

## Bộ package copy-paste

[Foundation](docs/packages/manifest-presets/foundation.json) · [UI](docs/packages/manifest-presets/ui.json) · [Economy/features](docs/packages/manifest-presets/economy.json).
Đây là các fragment `dependencies` dùng Git pin; hướng dẫn ghép và điều kiện phiên bản nằm trong [quickstart](docs/packages/quickstart.md).

Phân phối package: [GitHub private + manifest preset](docs/packages/registry.md), có hướng dẫn SSH/HTTPS và helper merge; không cần registry Dreamy.
