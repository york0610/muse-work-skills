[← 百寶袋](../README.md)

# 設計參考與測試範圍

## 哪些是官方說明？

[Meta 說明中心](https://www.meta.com/help/superintelligence/2797651547267109/)描述的是 Muse 內建技能。百寶袋是獨立社群專案。每個資料夾的 `SKILL.md` 依 [Agent Skills 公開規格](https://agentskills.io/specification) 編排名稱、說明和正文。額外的 `skill.yaml` 參考 [Muse 社群安裝實例](https://mossen.github.io/muse-skills/guides/install-muse-skills/)，方便支援這類設定的環境辨認技能。

各環境對欄位和保存方式的支援可能不同。試用頁本身已含完整文字，沒有固定寫入路徑，也不需把整個倉庫交給助理執行。

## 從社群經驗設計驗收題

下列是個別使用經驗。它們讓我們知道哪些情境值得測，無法代表所有帳號的表現。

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

## 首版測試做到哪裡

- **自動檢查**核對 16 份技能的格式、設定檔、試用頁、題庫對應、文件內部連結與 ZIP 內容。這不會執行 Muse。
- **獨立試跑**由另一個 AI 助手在未提供參考答案的情況下，試做交付前核對、飲料便當揪團、聚餐分帳、中斷後接手的首題。依結果補上查無紀錄和取消授權的處理。
- **尚未驗證**各版本 Muse 的儲存、跨對話觸發、排程採用及真實外部服務。32 個情境是讀者可以重做的手動驗收題。
