# Room Tone Spec

## 目標

確保主世界與主題界域在房間呈現上有清楚可感知的語氣差異，同時維持一套可重用的資料欄位與 runtime 介面。

這份 spec 的重點不是生成大量文字，而是定義什麼資料最少要存在，才能穩定表現 tone。

## Scope

- room metadata
- room description fields
- inspectable details
- tone tags
- 最小 look 行為

## Non-Goals

- 不在此 spec 定義完整建築內裝或所有物件互動
- 不強求所有房間都做時間流逝版本
- 不在此階段做複雜天氣系統

## 最小資料形狀

每個 starter room 至少要能表達：

```json
{
  "room_id": "frontier-road-01",
  "theme_id": "base_world",
  "realm_id": "sanguo-mainland",
  "tone_tags": ["war-torn", "dusty", "frontier"],
  "title": "邊郡官道",
  "desc": "...",
  "details": {
    "車轍": "...",
    "旗幟": "..."
  }
}
```

## 欄位需求

- `room_id`
  - 穩定 id
- `theme_id`
  - `base_world` 或某個主題 id
- `realm_id`
  - 房間所屬界域
- `tone_tags`
  - 供內容與 runtime 判斷 tone 的標籤
- `title`
  - 房間標題
- `desc`
  - 預設 look 文本
- `details`
  - inspectable keywords 與文本

## Tone 原則

### `base_world`

文字應偏向：

- 戰亂餘波
- 邊地壓力
- 官道風塵
- 官府與豪強的現實感

### `jinyong`

文字應偏向：

- 江湖傳聞
- 門派氣息
- 武學痕跡
- 人情債與試探感

### 禁止事項

- 不把不同主題的詞彙混進同一個普通房間
- 不在沒有 crossover 事件的情況下，讓 base-world 房間突然出現過重的仙怪或異界語彙

## Runtime 行為

- `look` 至少顯示 `title` 與 `desc`
- 玩家可對 `details` 內的關鍵字做 inspect or look-detail 類互動
- runtime 必須保留 `theme_id` / `realm_id` / `tone_tags`
- 若後續採用 `ExtendedRoom`，此 spec 的欄位應能自然映射過去

## 與 Evennia 的研究對應

- 第一優先研究 `ExtendedRoom`
- 如果 Phase 01 先不用 `ExtendedRoom`，也要保留未來可映射的欄位名與 detail 結構

## 接受標準

- starter 主世界房間與 `jinyong` 房間的 `look` 文風可明顯區分
- 每個 starter room 至少有 1 到 2 個 details 可檢視
- 匯入後 rooms 仍保留 `theme_id` / `realm_id` / `tone_tags`
- 未來加第二主題時，不需要重做房間欄位結構
