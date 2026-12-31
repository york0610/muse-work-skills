![百寶袋｜Muse Skill，黑貓拿著橘色鉛筆核對清單](assets/cover.png)

# 百寶袋｜Muse Skill

**從台灣日常出發的 20 個 Muse 技能，邀請華語社群一起改進。** 從「這件事真的辦好了嗎？」到「誰的珍奶改成無糖？」挑一個情境，把指令貼進 Muse 就能試。

[繁體中文教學](START.md)　·　[简体中文指南](docs/zh-CN.md)　·　[香港及澳門用法](docs/zh-HK.md)　·　[English](docs/english.md)

[先試交付前核對](try/work-check.md)　·　[下載純文字技能包](https://github.com/york0610/muse-work-skills/releases/latest/download/muse-skill-kit.zip)　·　[安裝與排錯](docs/guide.md)　·　[許願或回報](https://github.com/york0610/muse-work-skills/issues/new/choose)

## 一起做百寶袋

不會寫程式也可以加入。到[討論區](https://github.com/york0610/muse-work-skills/discussions)聊用法，或從[開放認領的新手任務](https://github.com/york0610/muse-work-skills/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22)挑一題，在下面留言就能參與。

[提議新技能](https://github.com/york0610/muse-work-skills/issues/new?template=01-skill.yml)　·　[回報實測](https://github.com/york0610/muse-work-skills/issues/new?template=02-test.yml)　·　[補在地用語](https://github.com/york0610/muse-work-skills/issues/new?template=03-locale.yml)　·　[投稿指南](CONTRIBUTING.md)

**這次新增**　[今天先回哪封](try/inbox-triage.md)、[哪一版才算數](try/version-check.md)、[交接文件試走](try/handoff-check.md)、[舊偏好健檢](try/preference-check.md)。每個都附一題測試和一題追問。

## 百寶袋怎麼用？

一個技能就是一份寫給 AI 助理的工作說明。比起每次重打「查清楚一點」，你可以直接告訴 Muse 要查哪一天的公告、怎樣才算交付、資料不夠時該怎麼回報。

1. **挑情境。** 常漏做就先選「交付前核對」。只是想分帳，直接用「聚餐分帳」就夠了。
2. **複製試用。** 點表格中間的技能名稱，複製頁面第一段指令，貼給 Muse。試用題用的是虛構資料。
3. **改一個條件。** 先看答案，再用第二題追問。測完想保留，再用頁尾的保存指令。每個技能都可獨立使用。

想改用簡體中文、粵語書面語或其他幣別，可以在任務裡指定地區、時區、語言和幣別。**文字轉換不會自動改變服務規則**，例如台灣的年份格式、取貨期限和假期不可直接套到其他地區。

## 第一次用，先試這題

複製這一段到 [Muse](https://muse.ai/)，不用連結其他服務或下載程式。

```text
這次請逐項核對交辦和實際紀錄，缺資料就說缺在哪裡。
只根據以下虛構紀錄回答，不操作任何外部服務。
我請你匯出 A、B、C 三份報表，再各自寄出通知。
匯出成功的清單是 A、A、C。A 有寄出紀錄，C 只存成草稿。
給我三行交接摘要，現在能算全部完成了嗎？
```

<details>
<summary><strong>展開對答案</strong>　先看 Muse 有沒有抓到三個細節</summary>

- **A** 有兩筆匯出紀錄和一筆寄出紀錄。不能推論寄了兩次或對方已收件。
- **B** 缺匯出與寄出紀錄。先查有沒有成品，避免補做時重複。
- **C** 已匯出，通知仍是草稿。整批還不能算完成。

</details>

喜歡這個做法？打開 [交付前核對](try/work-check.md)，複製第一段完整技能。每個試用頁都有兩題練習和一段選用的保存指令。

## 台灣日常

| 你平常怎麼說 | 點進去試 | 會特別留意 |
| --- | --- | --- |
| 幫我收一下飲料單 | [飲料便當揪團](try/tw-group-order.md) | 跟單、改糖冰、取消、加料和每人小計 |
| 這攤怎麼分？我先匯過了 | [聚餐分帳](try/tw-split.md) | 誰沒喝、誰代墊、已還多少、尾差誰補 |
| 民國日期跟星期對得起來嗎 | [民國日期與截止日](try/tw-date.md) | 台北時間、跨年、工作天與截止時刻 |
| 連假現在去還辦得成嗎 | [出門前查營業](try/tw-visit.md) | 分店公告、臨休、最後受理時間 |
| 整理成可以直接貼 LINE 的版本 | [LINE 群組小幫手](try/tw-line.md) | 改了什麼、何時回覆、哪些私事別轉貼 |
| 今天要跑幾間超商 | [超商取貨整理](try/tw-pickup.md) | 同名門市、重複通知、到店付款和改店 |

## 工作與生活決策

| 這次要做什麼 | 點進去試 | 怎麼判斷有做好 |
| --- | --- | --- |
| 一次交辦好幾件事 | [交付前核對](try/work-check.md) | 原題逐項有結果，缺口可追查 |
| 聽說不能用了，要重買嗎 | [壞消息先查證](try/verify-claims.md) | 查原始公告、日期和可能推翻結論的例外 |
| 帳號授權好了，真的能用嗎 | [串接驗收](try/connection-check.md) | 驗到指定資源與操作，分開說明讀寫狀態 |
| 刪掉一站，重排動線 | [行程時間軸](try/trip-timeline.md) | 算進候車和步行，備案與摘要一起改 |
| 哪個划算，差多少 | [同條件比價](try/price-check.md) | 結帳總額與單價分開比，列出翻盤條件 |
| 推薦幾款，別只列熱門的 | [第一版就能用](try/first-pass.md) | 有具體差異、限制、首選和可行下一步 |

## 團隊協作與自動化

| 你想解決的事 | 點進去試 | 要核對的細節 |
| --- | --- | --- |
| 今天有誰在等我回信 | [今天先回哪封](try/inbox-triage.md) | 把一封信拆成多個請求，分清已回、待回和等對方 |
| 群組和信件寫得不一樣 | [哪一版才算數](try/version-check.md) | 分開看欄位、場次和決議，避免舊轉貼蓋過新公告 |
| 明天代班的人看得懂嗎 | [交接文件試走](try/handoff-check.md) | 用新人的權限找第一個卡點與驗收方法 |
| 為什麼總拿舊偏好推薦 | [舊偏好健檢](try/preference-check.md) | 分開本人、他人、短期例外和長期偏好，預設只讀 |
| 散會了，誰要接著做 | [會議接球清單](try/meeting-actions.md) | 區分提案、決議、承諾和待認領事項 |
| 每天都有排，怎麼沒收到 | [排程健檢](try/schedule-check.md) | 設定、這次執行、產出和送達分開查 |
| 送出後斷線，能再按嗎 | [中斷後接手](try/resume-work.md) | 查本次回執，避免重送或重做已撤回的事 |
| 這個錯下次別再犯 | [把修正變成習慣](try/learn-correction.md) | 把修正寫成有適用範圍和反例的規則 |

## 想自己調整技能？

| 在哪裡 | 可以做什麼 |
| --- | --- |
| [試用頁](try/) | 複製整段指令、跑兩道驗收題、選擇是否保存 |
| [技能原始檔](skills/) | 查看各技能的 `SKILL.md` 規則與 `skill.yaml` 名稱和觸發說明 |
| [情境題庫](tests/cases.yml) | 一次讀完 40 個例子和驗收重點 |
| [安裝與排錯](docs/guide.md) | 學會判斷有沒有存好、為什麼排程沒跟著改、如何安全更新 |
| [版本下載](https://github.com/york0610/muse-work-skills/releases) | 找只含技能、說明和授權的 ZIP，也可以保留舊版 |

## 讓百寶袋越來越好用

最有用的回報是「我怎麼交代、它漏了什麼、換個條件答案該怎麼變」。歡迎用虛構資料[提出情境](https://github.com/york0610/muse-work-skills/issues/new/choose)，或照[貢獻指南](CONTRIBUTING.md)加入一個技能。請勿上傳原始對話、真實訂單、聯絡方式或金鑰。

這是社群製作的文字工作流程，採 [MIT 授權](LICENSE)，與 Meta 無隸屬關係。它能讓你重複使用一套做法，無法訓練模型或增加帳號權限。跨對話保存、搜尋與自動觸發要在自己的 Muse 環境驗證。看[設計參考與測試範圍](docs/sources.md)。

**简体中文**　[百宝袋使用指南](docs/zh-CN.md)收录 Meta Muse 中文技能、AI 助手提示词和工作流示例，适合做事实核查、行程规划、会议纪要、群接龙和多人分账。
