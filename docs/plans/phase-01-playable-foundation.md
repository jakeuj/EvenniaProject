# Phase 01：Playable Foundation

## 目標

用最小可玩切片證明這個專案的三個核心主張：

1. 三國主世界可以成立
2. 金庸江湖層有明顯不同的文字與互動氣質
3. 同一角色可以透過世界內機制跨入第一個主題界域

本 phase 的完成標準不是「系統都做完」，而是做出一條可玩 30 到 60 分鐘的路徑。

## 範圍

### In Scope

- Evennia game dir 初始化
- 第一條 base-world 起始動線
- 第一個 `jinyong` 主題切片
- 一個 `realm_access` 證明點
- 最小角色核心資料
- 最小 importer 路徑
- 房間 tone 與 inspectable details
- NPC 對話、傳聞、基本戰鬥、第一條主線骨架

### Out of Scope

- 第二主題模組
- 全量 importer 與雙向同步
- 複雜經濟、鍛造、門派大全、地圖大全
- 大規模 grid、wilderness、procedural world
- AI 自動直寫正式資料真相

## Phase 01 交付物

- 一個可啟動的 Evennia game dir
- 一條從主世界進入 `jinyong` 起始區的可玩動線
- 可讀的 starter data 與 schema
- 至少一條可重跑的 starter importer 路徑
- 一組最小 spec，讓後續實作不需要再重定義需求

## 工作順序

### 1. 建立實作基準面

先完成：

- 初始化 Evennia game dir
- 建立最小 typeclasses / commands / world import 入口位置
- 決定 starter importer 放置位置

完成標準：

- 專案可以正常啟動
- 有明確的 game repo 結構可承接後續 spec

### 2. 鎖定 starter specs

先完成以下 spec，再進大面積程式碼：

1. `theme-module-spec.md`
2. `starter-importer-spec.md`
3. `room-tone-spec.md`
4. `realm-access-spec.md`
5. `character-profile-spec.md`

原則：

- 先鎖資料契約，再鎖 importer，再鎖互動層
- 每份 spec 都要能對應一條驗證路徑

### 3. 做出 starter importer proof path

目標：

- 能從 `data/base_world/`
- `data/themes/jinyong/`
- `data/realm_access/`
- 匯入第一批 rooms / exits / NPC anchors / access anchors

限制：

- 只支援 starter slice 所需欄位
- 先做 upsert，不做危險刪除

### 4. 做出主世界 starter slice

最小路徑：

```text
邊郡小鎮
-> 官道
-> 城郊古戰場
-> 客棧
```

要證明：

- 看房間
- 基本移動
- 傳聞
- 主世界 tone 成立

### 5. 做出 `jinyong` starter slice

最小路徑：

```text
山林
-> 山洞
-> 小門派外圍
-> 練功場
```

要證明：

- 文字氣質與主世界不同
- 至少一個門派前置互動
- 至少一場基本戰鬥或試煉

### 6. 做出第一個 `realm_access` 證明點

目標：

- 玩家在主世界經過傳聞、線索、互動後，進入 `jinyong` 起始區
- 同一角色資料延續，不重建角色

推薦先做：

- 客棧傳聞 + 古戰場線索 + 山中入口

### 7. 掛上最小角色核心資料

只做 phase 01 真的需要的欄位：

- 基礎生命 / 能量
- 裝備槽骨架
- `global_reputation`
- `theme_overlays["jinyong"]`

原則：

- 不在此 phase 做完整成長樹
- 只做跨主題需要的資料延續

### 8. Smoke test 與內容修飾

至少確認：

- 新角色進入世界後能跑完整條 starter 路徑
- 房間 tone 沒有混成大雜燴
- `realm_access` 失敗與成功路徑都可理解
- 匯入流程可以重跑且不爆炸

## 規格與研究對應

- `theme-module-spec.md`
  - 先鎖 theme metadata 與 content pack 邊界
- `starter-importer-spec.md`
  - 研究 `Prototypes / Spawner`
- `room-tone-spec.md`
  - 研究 `ExtendedRoom`
- `realm-access-spec.md`
  - 研究 `EvMenu`
- `character-profile-spec.md`
  - 研究 `Traits`

## Done 定義

滿足以下條件就可以視為 Phase 01 完成：

- Evennia game dir 已建立並可本地啟動
- starter importer 可以從 version-controlled data 建立第一批世界物件
- 主世界與 `jinyong` 區域都可進入且 tone 明顯不同
- 同一角色可以透過一個世界內入口進入第一個主題區
- 角色的最小核心資料與主題 overlay 會保留下來
- 至少一條主線骨架與一個 side interaction 可跑通

## 下一步銜接

Phase 01 完成後，Phase 02 應聚焦：

- importer 模組化
- `theme_overlay` 規模化
- 第二主題驗證前的資料與接口穩定化
