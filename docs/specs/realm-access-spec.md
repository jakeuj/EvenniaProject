# Realm Access Spec

## 目標

定義玩家如何用同一角色，從三國主世界進入第一個 `jinyong` 主題界域，而且整個過程必須是世界內機制，不是純系統層 teleport 選單。

Phase 01 只要求做出一條穩定可驗證的入口路徑。

## Scope

- 一個主世界入口錨點
- 一條通往 `jinyong` 起始區的互動流程
- 進入成功與失敗的文本回饋
- 最小 gating 條件
- 成功後的角色資料延續

## Non-Goals

- 不做多入口 network
- 不做跨主題快傳系統
- 不做完整傳送門大全

## 首發路徑

推薦首發互動鏈：

```text
客棧傳聞
-> 古戰場線索
-> 山中入口互動
-> 進入 jinyong realm
```

## 最小資料形狀

```json
{
  "access_id": "sanguo-to-jianghu-frontier",
  "source_anchor_id": "battlefield-stela",
  "target_theme_id": "jinyong",
  "target_realm_id": "jianghu-frontier",
  "entry_method": "rumor_chain",
  "requirements": [],
  "success_flags": [],
  "failure_text": "...",
  "success_text": "..."
}
```

## 欄位需求

- `access_id`
  - 穩定 id
- `source_anchor_id`
  - 主世界入口錨點 id
- `target_theme_id`
  - 目標主題 id
- `target_realm_id`
  - 目標界域 id
- `entry_method`
  - 入口型態
- `requirements`
  - 進入前需要滿足的最小條件
- `success_flags`
  - 首次進入後要寫入角色的旗標
- `failure_text`
  - 條件不足時的文本
- `success_text`
  - 進入成功時的文本

## Runtime 行為

### 發現階段

- 玩家應先在世界內獲得入口線索
- 線索可以來自 NPC 對話、傳聞、物件觀察、或地點互動

### 互動階段

- 玩家到達入口 anchor 後，觸發引導式互動
- Phase 01 推薦用 `EvMenu` 或等價的 guided flow
- 玩家應看得出來這是世界事件，不是 debug teleport

### 成功階段

- 使用同一角色進入目標 room
- 不建立第二角色
- 寫入最小 `success_flags`
- 如尚未存在，建立對應 `theme_overlay`

### 失敗階段

- 條件不符時不能只回傳機械式錯誤
- 必須提供世界內可理解的失敗文本

## 最小 requirements

Phase 01 可接受的 gating：

- 已聽過某條客棧傳聞
- 已調查古戰場殘碑
- 已完成一個簡單前置互動

先不要把 gating 做成複雜數值門檻。

## 與 Evennia 的研究對應

- 第一優先研究 `EvMenu`
- 若初版不採用 EvMenu，也要保留可切換到 guided flow 的設計

## 接受標準

- 玩家能從主世界經過一條可理解的互動鏈進入 `jinyong` 起始區
- 成功與失敗都有清楚文本
- 同一角色持續存在
- 進入後會留下至少一個可檢查的角色旗標或 overlay 變化
- 此機制未來可重用到第二主題，不需重寫核心欄位結構
