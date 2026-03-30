# Theme Module Spec

## 目標

定義 `theme_module` 的最小資料契約，讓主題內容可以獨立於 Evennia runtime 存在，並能被 importer 與 `realm_access` 穩定引用。

Phase 01 只需要支援首發的 `jinyong` 模組，但欄位命名必須保留未來加入第二主題的彈性。

## Non-Goals

- 不在此 spec 定義完整門派資料表
- 不在此 spec 定義完整任務或 NPC schema
- 不要求第二主題現在就能落地

## Source of Truth

- `data/themes/<theme_id>/theme-module.json`
- 該模組引用的 `content_packs`

Evennia 物件不是 `theme_module` 真相來源；Evennia 只承接匯入結果。

## 必要欄位

```json
{
  "theme_id": "jinyong",
  "display_name": "金庸江湖",
  "realm_id": "jianghu-frontier",
  "entry_method": "rumor_chain",
  "faction_set": [],
  "energy_flavor": {},
  "content_packs": []
}
```

### 欄位定義

- `theme_id`
  - 穩定 slug
  - 用於資料夾命名、tag、overlay key
- `display_name`
  - 給文件、debug、admin UI 使用的人類可讀名稱
- `realm_id`
  - 此模組首發主要入口對應的界域 id
- `entry_method`
  - 首發入口機制類型
  - Phase 01 允許值：`rumor_chain`、`trail_passage`、`rift_event`、`escort_hook`
- `faction_set`
  - 主題內勢力或門派的最小集合
- `energy_flavor`
  - 將核心規則層語彙映射成主題顯示語彙
- `content_packs`
  - 指向實際內容包的清單

## `energy_flavor` 最小形狀

```json
{
  "resource_pool": "內力",
  "style_tree": "武學",
  "status_effect": "走火入魔"
}
```

要求：

- 只做顯示語彙映射，不在這裡定義公式

## `content_packs` 最小形狀

```json
[
  {
    "pack_id": "jinyong-starter-rooms",
    "kind": "rooms",
    "path": "packs/starter-rooms.json",
    "enabled_by_default": true
  }
]
```

允許的 `kind` 至少包含：

- `rooms`
- `npcs`
- `quests`
- `items`
- `rumors`

## 行為需求

- importer 讀到 `theme_module` 時，必須先驗證必要欄位是否齊全
- importer 必須能列出該模組啟用的 `content_packs`
- `realm_access` 必須能只透過 `theme_id` 與 `realm_id` 找到目標模組
- 角色的 `theme_overlays` 必須能用同一個 `theme_id` 對應到這個模組

## 驗證規則

- `theme_id` 必須唯一
- `realm_id` 必須是非空字串
- `content_packs` 至少要有一個啟用項目
- `entry_method` 必須屬於允許清單
- `energy_flavor` 只能描述顯示名稱，不能混入數值公式

## Phase 01 接受標準

- `data/themes/jinyong/theme-module.json` 符合 schema
- importer 能讀取該檔並列出 starter content packs
- `realm_access` 與 character overlay 都能用 `theme_id = "jinyong"` 穩定對接
- 日後加入第二主題時，不需要因為金庸命名而改動核心欄位名
