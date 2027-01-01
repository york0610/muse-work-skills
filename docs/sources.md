[← 百寶袋](../README.md)

# 設計參考與測試範圍

## 哪些是官方說明？

[Meta 說明中心](https://www.meta.com/help/superintelligence/2797651547267109/)描述的是 Muse 內建技能。百寶袋是獨立社群專案。每個資料夾的 `SKILL.md` 依 [Agent Skills 公開規格](https://agentskills.io/specification) 編排名稱、說明和正文。額外的 `skill.yaml` 參考 [Muse 社群安裝實例](https://mossen.github.io/muse-skills/guides/install-muse-skills/)，方便支援這類設定的環境辨認技能。

各環境對欄位和保存方式的支援可能不同。試用頁本身已含完整文字，沒有固定寫入路徑，也不需把整個倉庫交給助理執行。

## 從社群經驗設計驗收題

下列是個別使用經驗。它們讓我們知道哪些情境值得測，無法代表所有帳號的表現。

**v1.3.0** 的[脆上案例與設計對照](threads.md)分開列出貼文、作者補充、二手報導和新設計的虛構情境。新增四個技能，修訂兩個技能的追問題，共 28 個技能、56 道手動驗收題。

另以獨立 AI 助手試做三個模擬情境，未先提供解答。訂位題能認出兩份通知屬同一桌，並另列自動候補。脆文題能分辨兩人曾經回報與一人仍待查。授權題能只用摘要完成草稿，遇到驗證時沒有索取驗證碼。試跑後把「暫停這次操作」寫得更明確，避免讓人以為要解除連結。這些試跑未在 Muse 本體執行，也沒有實際訂票或改帳號權限。

| 參考資料 | 我們怎麼用 |
| --- | --- |
| [Rick Liu 在 Threads 分享自訂技能的觸發與排程](https://www.threads.com/@rick.ai.notes/post/Dgw46Tkkx-V) | 觸發說明寫使用者會講的話，把新對話與舊排程的驗收拆開。 |
| [由零開始在 Threads 分享交稿前的逐項檢查](https://www.threads.com/@musingfromzero/post/DhWqK5tDDRz) | 數量、來源和禁止事項各自對回原題，讀者能直接檢查結論。 |
| [Scarlett Chang 的 Threads 任務實測](https://scarlett-chang.com/article-meta-muse-threads-patrol.html) | 正文和搜尋頁可能出現不同數字，排程也可能等待授權。針對來源錯置與執行中斷另設案例。 |

## 參考過的開源設計

- [Superpowers 的交付驗證流程](https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md)啟發了「先看證據再報完成」。這裡用日常工作中的回執、交付位置和批次代號來驗收。
- [Skill Me 的會議行動整理](https://github.com/SkillMedev/skills/blob/main/skills/meeting-notes-to-actions/SKILL.md)示範如何追溯行動項目。百寶袋的題目特別處理臨時換人、詢問期限和對方承諾。
- [Anthropic 的技能設計工具](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md)提供用情境評估技能的思路。這裡把測試設計成任何人都能在聊天室操作的第一題和追問。

本專案自行撰寫技能正文和虛構情境。參考連結用於說明設計選擇，技能包不內含第三方程式。黑貓封面以 AI 生成及改字。

## 第二批技能怎麼來的

| 設計線索 | 百寶袋的做法 | 最容易混淆的情境 |
| --- | --- | --- |
| [Skill Me 的信件分流流程](https://github.com/SkillMedev/skills/blob/main/skills/email-triage/SKILL.md) | [今天先回哪封](../try/inbox-triage.md) 先看時限，再按請求辨認目前輪到誰，整理時不動信箱。 | 同一串只回答了一半，或只有自動回條。 |
| [Anthropic 的跨來源整合](https://github.com/anthropics/knowledge-work-plugins/blob/main/enterprise-search/skills/knowledge-synthesis/SKILL.md) | [哪一版才算數](../try/version-check.md) 把時間、場次、人數分開比，保留能回查的決議。 | 晚轉貼的舊公告看起來比正式變更新。 |
| [Anthropic 的文件協作與讀者測試](https://github.com/anthropics/skills/blob/main/skills/doc-coauthoring/SKILL.md) | [交接文件試走](../try/handoff-check.md) 依代班者的權限找出第一個卡點。 | 原作者知道共用區入口，新人連正確版本都找不到。 |
| [Muse 玩法研究所整理的過期記憶案例](https://muse.wealcalc.com/case/memory-overwrite-weekly-review/) | [舊偏好健檢](../try/preference-check.md) 分清對象、用途及有效期間，先列差異。 | 代同事下單或單日變更被永久當成本人偏好。 |

這些是重新設計的中文工作流程和虛構題目。第四項採用社群整理的個案，沒有把個別經驗當成普遍故障。

## v1.2.0 行程與長對話

- [互動式行程規劃範例](https://github.com/XiangXuX/codex.skills/blob/main/interactive-trip-planner/SKILL.md)把探索方向與定案分開。我們在[多日規劃](../try/trip-planner.md)加入住宿銜接、行李去向和費用單位，讓[途中更改](../try/trip-replan.md)保留原定限制。
- [跨對話交接技能](https://github.com/mihirduvedi/handoff-skill)提供了把決議、驗證狀態與下一步帶到新對話的做法。我們把它改寫為手機可複製的[交接卡](../try/chat-handoff.md)，並另外處理[原對話修改時漏掉條件](../try/stay-on-track.md)的情境。
- [Meta 資料管理說明](https://www.meta.com/help/superintelligence/2225571704857152/)提到可以詢問 Muse 已保存哪些資訊。保存、在新對話取用、正確套用是不同的驗收問題。這裡用可見的現況卡核對，沒有假設聊天越久模型就一定退化。

本版 24 個技能、48 道手動驗收題。使用獨立 AI 助手盲測新增的四個情境，並把其中一份交接卡交給看不到原對話的另一個助手。接手時保留了北區住宿、不租車和缺附件等限制。旅程試排也暴露出東站寄物卻要一路往西的衝突，已補入規則和驗收題。這些是模擬測試，沒有操作真實訂位或測量 Muse 的長期記憶。另有一份[手動跨對話練習](continuity.md)可在自己的環境重做。

## v1.1.0 測試範圍

本版共有 20 組技能、40 道手動驗收題。另一個 AI 助手在未收到參考答案的情況下，分別試做四個新增技能的首題和追問。交接題顯示「缺入口」可能比「選錯檔案」更早發生，驗收條件已納入這個差異。試跑沒有存取真實信箱、記憶或共用檔，也未驗證 Muse 帳號的觸發行為。

## v1.0.0 首版測試紀錄

- **自動檢查**核對 16 份技能的格式、設定檔、試用頁、題庫對應、文件內部連結與 ZIP 內容。這不會執行 Muse。
- **獨立試跑**由另一個 AI 助手在未提供參考答案的情況下，試做交付前核對、飲料便當揪團、聚餐分帳、中斷後接手的首題。依結果補上查無紀錄和取消授權的處理。
- **尚未驗證**各版本 Muse 的儲存、跨對話觸發、排程採用及真實外部服務。32 個情境是讀者可以重做的手動驗收題。
