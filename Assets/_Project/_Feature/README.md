# Project feature integrations

These are host-owned, imported samples; folder names describe features, not package versions.
Preserve local bindings, prefab overrides and GUIDs. Do not reimport over these folders blindly.

| Folder | Source at import | Current provider in template |
| --- | --- | --- |
| Settings | Dreamy Settings 0.2.2 sample, subsequently customized | package.json in com.dreamy.feature.settings |
| Shop | Dreamy Shop 0.1.2 sample, subsequently customized | package.json in com.dreamy.feature.shop |
| Economy | Dreamy Economy Contracts 0.2.1 samples, subsequently customized | package.json in com.dreamy.feature.economy |
| Feedback | Dreamy Feedback 0.4.0 samples | manifest/lock for com.dreamy.feedback |

The dated version comes from the old import path; it does not claim that source remained unchanged.
Current package/API versions are recorded in the catalog and manifest/lock. Changes to package
source belong in dreamy-package-sandbox; project wiring and customized prefabs belong here.
