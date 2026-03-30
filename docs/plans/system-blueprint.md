# Evennia 金庸武俠世界專案目錄 + 模組拆分藍圖

> 用途：提供給 Codex 作為 **從頭開始建立 Evennia 金庸武俠世界專案** 的執行藍圖。  
> 核心定位：**Evennia = Runtime、Systems = 武俠引擎、world-graph = 世界真相、AI = 內容生成器**

---

## 1. 目標

本文件要解決的不是單純「開一個 Evennia 專案」，而是建立一套適合下列需求的專案骨架：

- 武俠 MUD / MU* 世界
- 金庸風世界內容
- world-graph / mapmd-json / area scaffold 驅動
- AI 生成房間、NPC、任務、傳聞
- 後續可擴充成多門派、多主城、多事件的大型世界

本藍圖的主要目標：

1. 明確切分 **Evennia runtime** 與 **遊戲核心邏輯**
2. 讓 **資料驅動世界建構** 能穩定落地
3. 讓 Codex 能依照模組邊界逐步實作
4. 保留未來替換成原創武俠 IP / 三國武俠 / 仙俠變體的可能

---

## 2. 核心架構原則

### 2.1 分層原則

```text
AI Tools
    ↓
world/data JSON   ← 唯一真相
    ↓
Importer
    ↓
Evennia Objects
    ↓
Commands
    ↓
Services
    ↓
Systems
    ↓
Domain
```

### 2.2 設計原則

- **Evennia 不等於遊戲規則本體**
- **world-graph / JSON 才是世界真相來源**
- **Typeclasses 只承載物件存在與掛載資料**
- **Combat / Sect / Quest / Reputation 等規則邏輯集中在 systems**
- **Command 只做輸入轉譯**
- **AI 負責內容草稿，不負責核心規則真相**
- **Domain 盡量不依賴 Evennia**

---

## 3. 建議專案目錄

```text
mygame/
├─ server/                        # Evennia 核心設定（盡量少改）
│
├─ world/                         # 世界拓樸（Graph-first）
│  ├─ world-graph.json
│  ├─ regions/
│  ├─ areas/
│  ├─ clusters/
│  ├─ rooms/
│  └─ progression/
│
├─ data/                          # 純資料（IP / Config / JSON）
│  ├─ sects/
│  ├─ martial/
│  ├─ npcs/
│  ├─ quests/
│  ├─ items/
│  ├─ events/
│  └─ lore/
│
├─ game/                          # 核心遊戲邏輯
│  ├─ typeclasses/
│  │   ├─ characters/
│  │   ├─ npcs/
│  │   ├─ rooms/
│  │   ├─ items/
│  │   └─ exits/
│  │
│  ├─ commands/
│  │   ├─ movement/
│  │   ├─ combat/
│  │   ├─ social/
│  │   ├─ sect/
│  │   └─ admin/
│  │
│  ├─ systems/
│  │   ├─ combat/
│  │   ├─ martial/
│  │   ├─ sect/
│  │   ├─ reputation/
│  │   ├─ relationship/
│  │   ├─ inventory/
│  │   ├─ economy/
│  │   ├─ quest/
│  │   └─ event/
│  │
│  ├─ domain/
│  │   ├─ entities/
│  │   ├─ value_objects/
│  │   ├─ aggregates/
│  │   └─ rules/
│  │
│  ├─ services/
│  │   ├─ combat_service.py
│  │   ├─ sect_service.py
│  │   ├─ quest_service.py
│  │   └─ progression_service.py
│  │
│  ├─ scripts/
│  │   ├─ world_tick.py
│  │   ├─ npc_ai.py
│  │   ├─ event_scheduler.py
│  │   └─ rumor_system.py
│  │
│  └─ utils/
│
├─ infrastructure/
│  ├─ importers/
│  │   ├─ world_importer.py
│  │   ├─ npc_importer.py
│  │   └─ quest_importer.py
│  │
│  ├─ exporters/
│  │   ├─ mapmd_exporter.py
│  │   └─ analytics_exporter.py
│  │
│  ├─ persistence/
│  └─ cache/
│
├─ ai/
│  ├─ generators/
│  │   ├─ room_generator.py
│  │   ├─ npc_generator.py
│  │   └─ quest_generator.py
│  │
│  ├─ validators/
│  │   ├─ world_consistency.py
│  │   └─ balance_checker.py
│  │
│  ├─ prompts/
│  └─ pipelines/
│
├─ tools/
│  ├─ world_builder/
│  ├─ map_editor/
│  ├─ graph_visualizer/
│  └─ debug_tools/
│
├─ web/
│
└─ docs/
   ├─ architecture.md
   ├─ world-design.md
   ├─ sect-design.md
   ├─ combat-design.md
   └─ coding-plan.md
```

---

## 4. 目錄責任說明

### 4.1 `server/`
Evennia 內建 server / settings / launcher 相關內容。

原則：

- 盡量少改
- 除非是 Evennia 啟動設定、安裝設定、路由設定，否則不要把遊戲邏輯塞進來

---

### 4.2 `world/`
這裡放 **世界拓樸真相**。

包含：

- 世界總圖 `world-graph.json`
- region / area / cluster / room scaffold
- progression map
- 區域間連通結構

這層的定位是：

```text
世界怎麼長
```

不是：

```text
這個房間裡戰鬥怎麼算
```

---

### 4.3 `data/`
這裡放 **內容資料**，與 runtime 分離。

建議拆資料夾而不是所有 json 都丟一起：

```text
data/
├─ sects/
├─ martial/
├─ npcs/
├─ quests/
├─ items/
├─ events/
└─ lore/
```

用途：

- 門派定義
- 武學定義
- NPC 靜態資料
- 任務定義
- 物品定義
- 江湖事件模板
- lore / 傳聞 / 書籍 / 告示

這層的定位是：

```text
世界裡有哪些內容
```

---

### 4.4 `game/typeclasses/`
這層是 Evennia 物件類別。

例如：

- `Character`
- `NPC`
- `Room`
- `Item`
- `Exit`

責任：

- 決定物件類型
- 決定 at_object_creation 初始化欄位
- 提供 Evennia hook
- 掛 db / ndb / tags / locks

不建議在這裡放：

- 完整 combat formula
- 門派加入規則
- 任務完成判定
- 大量經濟邏輯

---

### 4.5 `game/commands/`
這層是玩家指令入口。

例如：

- 移動：`go`, `north`, `south`
- 戰鬥：`attack`, `perform`, `flee`
- 社交：`say`, `ask`, `rumor`
- 門派：`join`, `apprentice`, `skills`
- 管理：`spawn`, `reloadworld`

原則：

- Command 只接收輸入
- Command 不直接實作深層規則
- Command 應呼叫 service / system

---

### 4.6 `game/systems/`
這是專案的核心。

這層就是：

```text
武俠引擎
```

建議模組如下：

#### `combat/`
- 命中判定
- 傷害計算
- 狀態效果
- 戰鬥 tick
- 忙亂 / 中毒 / 點穴 / 走火入魔

#### `martial/`
- 武學樹
- 熟練度
- perform 解鎖
- 內功 / 輕功 / 招架效果

#### `sect/`
- 入門規則
- 門派相性
- 師父收徒
- 逐出門牆
- 門派技藝權限

#### `reputation/`
- 善惡值
- 江湖名聲
- 門派名望
- 區域聲望

#### `relationship/`
- 師徒
- 結義
- 仇敵
- NPC 關係網

#### `inventory/`
- 裝備
- 背包
- 使用道具
- 掉落與撿取

#### `economy/`
- 商店
- 物價
- 任務報酬
- 黑市 / 特殊交易

#### `quest/`
- 任務狀態
- 任務條件
- 任務分支
- 交付與獎勵

#### `event/`
- 世界事件
- 傳聞散播
- 懸賞系統
- 勢力衝突

---

### 4.7 `game/domain/`
這裡放純邏輯模型，盡量不依賴 Evennia。

可包含：

- `entities/`
- `value_objects/`
- `aggregates/`
- `rules/`

範例：

- `CharacterStats`
- `MartialArt`
- `Sect`
- `Reputation`
- `CombatAction`
- `DamageResult`

目的：

- 讓核心規則更容易測試
- 讓 AI 或工具鏈可以理解真正的業務模型
- 讓未來切換 runtime 時不必重寫全部規則

---

### 4.8 `game/services/`
這層是 Use Case / Application Service。

用途：

- 把 command 請求轉成業務操作
- 協調 typeclass 與 systems
- 做輸入檢查、流程編排、回傳結果

例子：

- `combat_service.py`
- `sect_service.py`
- `quest_service.py`
- `progression_service.py`

典型流程：

```text
Command
→ Service
→ System
→ Domain
→ 回傳結果給 Command / Typeclass
```

---

### 4.9 `game/scripts/`
這裡放 Evennia Script，負責世界持續運作。

例如：

- `world_tick.py`
- `npc_ai.py`
- `event_scheduler.py`
- `rumor_system.py`

用途：

- 背景輪詢
- 世界事件排程
- NPC 巡遊
- 傳聞散播
- 每秒 / 每數秒狀態更新

這層不是資料定義，而是：

```text
世界正在發生什麼
```

---

### 4.10 `infrastructure/`
這層放外部整合、資料匯入匯出、持久化映射。

#### `importers/`
最重要。

例如：

- `world_importer.py`
- `npc_importer.py`
- `quest_importer.py`

角色：

```text
world/data JSON
    ↓
create/update Evennia objects
```

#### `exporters/`
例如：

- 匯出 mapmd-json
- 匯出分析資料
- 匯出世界快照

#### `persistence/`
- JSON / DB 轉換
- Repository-like helper
- Cache strategy

---

### 4.11 `ai/`
這層是 AI 工具鏈。

不是直接讓 AI 操作 runtime，而是讓 AI 產生：

- 房間描述草稿
- NPC 對話草稿
- 支線任務草稿
- lore / 傳聞 / 書信 / 告示草稿

建議子目錄：

#### `generators/`
- `room_generator.py`
- `npc_generator.py`
- `quest_generator.py`

#### `validators/`
- `world_consistency.py`
- `balance_checker.py`

#### `prompts/`
- 提示模板
- 格式規範
- system prompt / schema prompt

#### `pipelines/`
- area scaffold → room generation
- NPC batch generation
- quest generation + validation

---

### 4.12 `tools/`
放各種開發者工具。

例如：

- 世界編輯器
- 地圖檢視器
- graph 視覺化
- consistency checker
- debug CLI

---

### 4.13 `docs/`
給人和 AI 都能讀的規格文件。

至少建議有：

- `architecture.md`
- `world-design.md`
- `sect-design.md`
- `combat-design.md`
- `coding-plan.md`

如果要給 Codex 執行，這裡很重要。

---

## 5. 模組邊界設計

### 5.1 Typeclasses 只負責存在，不負責規則

範例：

```python
class Character(DefaultCharacter):
    def at_object_creation(self):
        self.db.stats = {}
        self.db.skills = {}
        self.db.sect = None
```

這裡可以做：

- 初始化欄位
- Evennia hook
- 顯示相關 helper

這裡不要做：

- 戰鬥公式
- 門派規則
- 任務判定引擎
- 事件排程

---

### 5.2 Command 不直接寫核心邏輯

不建議：

```python
class CmdAttack(Command):
    def func(self):
        # 直接在這裡寫命中與傷害公式
        ...
```

建議：

```python
class CmdAttack(Command):
    def func(self):
        result = combat_service.attack(self.caller, self.target)
        self.caller.msg(result.message)
```

---

### 5.3 Service 負責用例流程

例子：

```python
def attack(attacker, target, skill_id=None):
    action = build_action(attacker, target, skill_id)
    result = combat_engine.resolve(action)
    apply_result(attacker, target, result)
    return result
```

---

### 5.4 System 負責規則計算

例子：

```python
combat_engine.resolve(action)
martial_engine.calculate_bonus(...)
sect_rules.can_join(...)
quest_engine.check_completion(...)
```

---

### 5.5 Domain 負責穩定模型

例如：

- `DamageResult`
- `CombatSnapshot`
- `SectRequirement`
- `QuestStage`
- `ReputationDelta`

這層應保持可測試、低耦合。

---

## 6. world-graph 與 runtime 的整合方式

### 6.1 world-graph 是唯一真相來源

範例：

```json
{
  "room_id": "inn_main_hall",
  "title": "悅來客棧大堂",
  "area": "starter_town",
  "tags": ["#inn", "#rumor", "#social"],
  "exits": [
    {"direction": "north", "target": "inn_guest_room"},
    {"direction": "south", "target": "town_square"}
  ]
}
```

### 6.2 importer 負責轉成 Evennia 物件

流程：

```text
world-graph / area json
    ↓
world_importer
    ↓
create/update Room / Exit / NPC / Item
```

### 6.3 runtime 不應反向污染 world-graph

原則：

- 遊戲中動態狀態可以存 Evennia db
- 但靜態世界結構不要直接在 runtime 手改成唯一來源
- 結構性變更應回到 world/data 檔案

---

## 7. 戰鬥模組拆分藍圖

建議目錄：

```text
game/systems/combat/
├─ engine.py
├─ hit.py
├─ damage.py
├─ cost.py
├─ status.py
├─ target_selection.py
├─ cooldown.py
└─ rules.py
```

### 7.1 各檔案責任

- `engine.py`：戰鬥流程協調器
- `hit.py`：命中、閃避、招架
- `damage.py`：最終傷害
- `cost.py`：內力、體力、資源消耗
- `status.py`：中毒、內傷、封穴、忙亂
- `target_selection.py`：目標選擇
- `cooldown.py`：技能冷卻與節奏
- `rules.py`：綜合規則常數與策略

### 7.2 對外介面

```python
result = combat_engine.resolve(action)
```

Command / Service 不應知道內部細節。

---

## 8. 武學模組拆分藍圖

建議目錄：

```text
game/systems/martial/
├─ martial_engine.py
├─ skill_tree.py
├─ internal_power.py
├─ lightness_skill.py
├─ parry.py
├─ performs.py
└─ progression.py
```

責任：

- 技能熟練度
- 武學前置條件
- perform 解鎖
- 內功對戰鬥的修正
- 輕功 / 招架影響
- 武學成長節奏

---

## 9. 門派模組拆分藍圖

建議目錄：

```text
game/systems/sect/
├─ sect_model.py
├─ rules.py
├─ join_flow.py
├─ apprenticeship.py
├─ skill_access.py
├─ relation_matrix.py
└─ discipline.py
```

責任：

- 門派加入條件
- 師父收徒
- 門派武學可學清單
- 正邪 / 中立陣營關係
- 門規與懲罰

---

## 10. 任務與事件模組拆分藍圖

### 10.1 Quest

```text
game/systems/quest/
├─ quest_engine.py
├─ conditions.py
├─ rewards.py
├─ branches.py
└─ state_machine.py
```

### 10.2 Event

```text
game/systems/event/
├─ world_events.py
├─ rumor_engine.py
├─ bounty_system.py
├─ faction_conflict.py
└─ scheduler_hooks.py
```

用途：

- 支線任務
- 主線分支
- 懸賞
- 傳聞散播
- 世界事件
- 勢力變動

---

## 11. 建議資料檔拆分

### 11.1 `world/`
- `world-graph.json`
- `regions/*.json`
- `areas/*.json`
- `rooms/*.json`
- `progression/*.json`

### 11.2 `data/sects/`
- `shaolin.json`
- `wudang.json`
- `huashan.json`
- `beggar_sect.json`

### 11.3 `data/martial/`
- `fist_basics.json`
- `sword_basics.json`
- `shaolin_skills.json`
- `wudang_skills.json`
- `internal_arts.json`

### 11.4 `data/npcs/`
- `starter_town_npcs.json`
- `inn_npcs.json`
- `mountain_bandits.json`

### 11.5 `data/quests/`
- `starter_mainline.json`
- `inn_sidequests.json`
- `escort_quest.json`

### 11.6 `data/items/`
- `weapons.json`
- `armor.json`
- `medicine.json`
- `books.json`

### 11.7 `data/events/`
- `rumor_templates.json`
- `bounties.json`
- `world_events.json`

---

## 12. AI 模組插點設計

AI 最適合生成：

- 房間描述
- NPC 對話
- 任務草稿
- 傳聞
- 門派 lore
- 書信 / 告示 / 書籍內容

AI 不適合當唯一真相來源的部分：

- 戰鬥平衡
- 經濟平衡
- 權限安全
- 世界狀態一致性
- 排程真相
- 關鍵公式

### 12.1 推薦 pipeline

```text
area scaffold
→ room generator
→ npc generator
→ quest generator
→ validator
→ importer
→ runtime world
```

### 12.2 validator 職責

- 出口是否互通
- room id 是否唯一
- NPC / quest 參照是否存在
- 武學前置條件是否可達
- 任務鏈是否斷裂
- 地區 progression 是否合理

---

## 13. 建議 Coding Plan（給 Codex 的執行順序）

### Phase 0：專案初始化
目標：

- 建立 Evennia 專案
- 建立基礎目錄
- 建立 typeclasses / commands / systems / services / infrastructure 骨架
- 建立 docs 目錄與基礎設計文件

交付：

- 空骨架 repo
- import path 正常
- 啟動成功

---

### Phase 1：最小可運行 Runtime
目標：

- 角色建立
- 房間移動
- Room / Exit / Character typeclass
- 基礎指令
- starter 區域房間可走通

交付：

- `Character`, `Room`, `Exit`, `NPC`
- movement commands
- starter rooms

---

### Phase 2：world importer
目標：

- 從 `world/world-graph.json` 建立房間與出口
- 建立同步 / 重建機制
- 支援 area 級別匯入

交付：

- `world_importer.py`
- 匯入 CLI / admin command
- 10~20 房間 demo 區域

---

### Phase 3：戰鬥最小版
目標：

- attack
- flee
- 基本命中與傷害
- NPC 戰鬥
- 掉落最小版

交付：

- `combat_service.py`
- `game/systems/combat/*`
- `CmdAttack`, `CmdFlee`

---

### Phase 4：門派與武學最小版
目標：

- 一個門派 demo
- 一條入門武學
- 內功 / 輕功最小版
- perform 最小版

交付：

- `sect_service.py`
- `martial_engine.py`
- `shaolin.json` 或其他 demo sect

---

### Phase 5：任務與傳聞
目標：

- 一條主線
- 3~5 條支線
- rumor system
- NPC 對話互動

交付：

- `quest_engine.py`
- `rumor_system.py`
- starter town 劇情線

---

### Phase 6：AI 生成接軌
目標：

- area scaffold → room generation
- NPC 批次生成
- quest draft generation
- consistency validator

交付：

- `ai/generators/*`
- `ai/validators/*`
- pipeline scripts

---

## 14. 第一版最推薦的垂直切片

不要一開始就做整個金庸全圖。

建議先做：

```text
小鎮
→ 官道
→ 客棧
→ 山林
→ 山洞
→ 小門派外圍
→ 邪道據點
```

第一版核心內容：

- 10~20 房間
- 5 個 NPC
- 3 種敵人
- 1 門派
- 1 條主線
- 3 條支線
- 基本戰鬥
- 基本商店
- 基本傳聞

目標：

```text
做出可玩 30~60 分鐘的版本
```

---

## 15. 對 Codex 的執行要求

Codex 實作時，請遵守以下原則：

1. **先建骨架，再補功能**
2. **不要把所有邏輯塞進 typeclasses**
3. **不要把 combat / quest / sect 規則寫死在 commands**
4. **先實作 importer，讓世界生成可自動化**
5. **所有核心系統應有清楚 public API**
6. **world/data 層是靜態真相來源**
7. **runtime 狀態與靜態資料分離**
8. **優先完成垂直切片，不要先鋪滿大世界**
9. **AI 只生成草稿，validator 要把關**
10. **每個 phase 完成後都要能跑、能測、能驗證**

---

## 16. 一句話總結

這個專案的最佳實作方向不是：

```text
把 Evennia 當成所有規則都直接塞進去的大雜燴
```

而是：

```text
Evennia = Runtime
Systems = 武俠引擎
world-graph = 世界真相
AI = 內容生成器
```

這樣才能同時支援：

- 武俠規則擴充
- AI 生成內容
- world-graph / mapmd-json 工具鏈
- 長期維護
- 未來 IP 替換
