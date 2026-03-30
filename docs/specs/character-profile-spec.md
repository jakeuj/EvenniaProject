# Character Profile Spec

## 目標

定義同一角色跨主題冒險所需的最小持久資料模型，讓角色在進入 `jinyong` 主題後仍保有主世界進度，同時又能掛上主題專屬 overlay。

Phase 01 只做最小可玩集合，不做完整 RPG 成長系統。

## Scope

- `core_profile`
- `theme_overlays`
- 最小聲望欄位
- 最小資源欄位
- 首次進入主題時的 overlay 建立規則

## Non-Goals

- 不做完整技能樹
- 不做完整裝備系統
- 不做完整經脈、屬性點、職業模板

## 核心原則

- 角色只有一個
- `core_profile` 是跨主題共享層
- `theme_overlays` 是主題附加層
- 任何主題資料都不能迫使系統複製整個角色

## 最小資料形狀

```json
{
  "core_profile": {
    "level": 1,
    "resource_pool": {
      "hp": 100,
      "energy": 50
    },
    "equipment_slots": ["weapon", "body"],
    "global_reputation": {}
  },
  "theme_overlays": {
    "jinyong": {
      "theme_reputation": {},
      "faction_affinities": {},
      "flags": []
    }
  }
}
```

## `core_profile` 最小欄位

- `level`
- `resource_pool.hp`
- `resource_pool.energy`
- `equipment_slots`
- `global_reputation`

這些欄位必須不依賴任何單一 IP 名詞。

## `theme_overlays` 最小欄位

每個 `theme_id` 對應一個 overlay：

- `theme_reputation`
- `faction_affinities`
- `flags`

Phase 01 先不要加入過多複雜數值。

## 建立時機

- 新角色建立時，只初始化 `core_profile`
- 第一次進入 `jinyong` 主題時，若 `theme_overlays["jinyong"]` 不存在，才建立它

## Runtime 行為

- 主世界玩法主要讀 `core_profile`
- 主題玩法可讀 `core_profile` 加上對應 overlay
- `realm_access` 成功後可寫入 overlay flags
- 基本戰鬥至少能讀取 `hp` 與 `energy`

## 與 Evennia 的研究對應

- 第一優先研究 `Traits`
- 若 Phase 01 先不用 Traits，也要保持欄位意義清楚，讓後續可以平滑遷移

## 接受標準

- 同一角色從主世界進入 `jinyong` 後，不建立新角色
- 第一次進入 `jinyong` 時會建立最小 overlay
- `core_profile` 不使用金庸限定命名
- `global_reputation` 與 `theme_reputation` 至少在資料模型上明確分離
- 未來加入第二主題時，只需新增第二個 overlay，而不是重構角色主資料
