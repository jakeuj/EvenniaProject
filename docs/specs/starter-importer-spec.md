# Starter Importer Spec

## 目標

建立第一條可重跑的 importer 路徑，將 version-controlled starter data 轉成 Evennia 內可用的 rooms、exits、NPC anchors 與 `realm_access` anchors。

Phase 01 的 importer 只需支援 starter slice，不追求完整通用化。

## Non-Goals

- 不做危險的遞迴刪除或全量清空重建
- 不做完整 diff engine
- 不在此階段支援所有未來 content kind

## Inputs

- `data/base_world/sanguo_mainland.json`
- `data/themes/jinyong/theme-module.json`
- `data/realm_access/sanguo_to_jianghu_frontier.json`
- `data/schemas/*.json`

## Outputs

- Evennia rooms
- Evennia exits
- starter NPC anchor objects or prototypes
- `realm_access` 入口 anchor
- 匯入摘要報告

## Source of Truth 原則

- JSON 與 schema 是真相來源
- Evennia database 是 projection
- importer 必須偏向 `upsert`，不可把手動創作內容當作唯一真相

## 最小功能

### 1. Schema validation

在任何寫入前：

- 載入 JSON
- 驗證必要欄位
- 缺欄位時停止匯入並回報明確錯誤

### 2. Stable external ids

starter world 內每個可匯入節點都需要穩定外部 id，例如：

- room node id
- exit id
- npc anchor id
- realm access id

importer 必須依 stable id 做 `create-or-update`。

### 3. Room import

必須支援：

- 建立 rooms
- 寫入基礎描述
- 寫入 `theme_id`
- 寫入 `realm_id`
- 寫入 `tone_tags`

### 4. Exit import

必須支援：

- 用 node-to-node 關係建立 exits
- 找不到任一端 room 時，拒絕建立並回報錯誤

### 5. Realm access anchor import

必須支援：

- 在主世界建立入口錨點
- 將它與目標 `theme_id` / `realm_id` 連結
- 保留後續由 EvMenu 或互動流程接管的空間

## 執行介面

Phase 01 至少要有：

- 一個可被測試或 shell 呼叫的 importer entrypoint

可接受形式：

- Python module function
- admin command wrapper
- Evennia-side builder/admin command

但核心匯入邏輯不可只藏在互動式 builder 手動步驟中。

## 匯入順序

1. validate schemas and data
2. load `base_world` nodes
3. create or update starter rooms
4. create exits
5. load `theme_module` metadata
6. create theme-side starter rooms or anchors
7. load `realm_access`
8. create or update access anchors
9. output summary

## 與 Evennia 的最小對接需求

- 優先研究 `Prototypes / Spawner`
- 若直接建立物件比 prototype 更簡單，可在 Phase 01 採用直接建立，但必須保留未來轉成 prototype 的穩定 id
- importer 建出的物件需可被後續的 room presentation、NPC dialogue、realm access 系統引用

## 接受標準

- 匯入指令可重跑
- 第二次匯入不會產生同 stable id 的重複 rooms
- starter 路徑所需 rooms 與 exits 會被建立
- 至少一個 `realm_access` anchor 會被建立
- 匯入摘要能列出 create / update / skip / error 數量
