# 加入百寶袋協作

歡迎繁中、簡中、粵語或英文投稿。登入 GitHub 後，從你最熟的事情開始。不必先成為倉庫成員，也不必把 Muse 連到 GitHub。

| 我想做的事 | 從哪裡開始 |
| --- | --- |
| 問怎麼用、分享自己的做法 | [進討論區](https://github.com/york0610/muse-work-skills/discussions) |
| 花五分鐘幫忙試一題 | [做一次跨對話練習](docs/continuity.md)，或[查看可認領的任務](https://github.com/york0610/muse-work-skills/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22) |
| 想要一個新技能或已有草稿 | [填技能提案](https://github.com/york0610/muse-work-skills/issues/new?template=01-skill.yml) |
| 測出漏項或確認某種情境可用 | [填實測回報](https://github.com/york0610/muse-work-skills/issues/new?template=02-test.yml) |
| 改善台灣、港澳或其他華語地區的說法 | [補在地用語](https://github.com/york0610/muse-work-skills/issues/new?template=03-locale.yml) |

## 第一個貢獻可以只是一則留言

沒有開放中的任務時，可參考已結案的[飲料改單實測](https://github.com/york0610/muse-work-skills/issues/1)、[港澳用語](https://github.com/york0610/muse-work-skills/issues/2)或[便當團購案例](https://github.com/york0610/muse-work-skills/issues/3)。換一個條件測試，另填實測回報即可。

**好例子**　「兩人跟單，其中一人後來改成少冰。助手把兩杯都改了。希望只改發話者那一杯。若他說兩杯都改，結果就應不同。」

請以虛構資料代替真名、客戶、私訊、精確地址、交易紀錄和識別碼。不要貼登入資訊。若引用他人作品，附原始來源與授權，避免把整份第三方技能直接搬入。

## 第一次送出 Pull Request

1. **改一句說明**可以直接在 GitHub 打開文件，點鉛筆編輯並預覽差異。依畫面提示把變更存到你的分支或副本，選擇提出修改。
2. **改技能或新增測試**可以先 [Fork 倉庫](https://github.com/york0610/muse-work-skills/fork)，把自己的副本下載到電腦，開一個短分支。照下方流程產生試用頁並提交，推回自己的副本。
3. 到 [Pull requests](https://github.com/york0610/muse-work-skills/pulls) 選 **New pull request**。跨倉庫時選 **compare across forks**。目標選 `york0610/muse-work-skills` 的 `main`，來源選你修改的分支。檢查差異中沒有私人資料，再描述改動和實測結果。
4. 投稿後可以繼續修改同一個分支。GitHub Actions 檢查檔案與試用頁，維護者再看情境、反例和資料使用範圍。合併後會先出現在主分支，已發布的舊 ZIP 不會改變。

只想提供文字也歡迎直接貼在提案內。討論時對事不對人，指出觸發問題的條件，尊重不同地區的用語。

## 修改或增加技能

1. 先找最接近的情境。修正小缺口通常只需修改原本的 `skills/代號/SKILL.md`。新增技能時用小寫英數和單一連字號，名稱與資料夾一致。
2. 參考 [聚餐分帳](skills/tw-split/SKILL.md) 的格式。說明先寫中文使用情境，再加簡短英文。第一個一級標題是繁中名稱。讓技能單獨貼到聊天也能使用，不依賴其他技能或外部腳本。
3. 在 [tests/cases.yml](tests/cases.yml) 以相同代號增加 `english`、`example`、`expect`、`follow_up` 和 `check`。至少有一題會因為更正、例外或證據不足而改變決定。寫出可核對的結果，不用指定模型逐字作答。
4. 更新 [README](README.md)、[使用說明](START.md) 與相關語言指南。首頁請用 `[中文名](try/代號.md)`。若參考開源專案，附上[設計來源](docs/sources.md)。
5. 使用 Python 3.11 以上，在專案目錄執行以下指令。建議搭配虛擬環境，這些是維護者工具，一般使用者不必安裝。

```sh
python -m pip install -r requirements-dev.txt
python tools/build.py --write
python tools/build.py --zip
```

第一個建置指令會重建 `skill.yaml` 和 `try/` 試用頁，請一併提交。第二個指令會檢查名稱、格式、試用頁同步、說明連結及 ZIP 完整性。不要直接修改產生的檔案。

## 試用後再投稿

先只貼題目和技能，把參考答案留在對話外。記下漏掉哪些條件。再試一次反例，確認規則不會變成一刀切的限制。若有在 Muse 測試，請說明是貼進對話、保存後點名，還是另開對話自動觸發。只做格式檢查或在其他助手試跑，也請照實說明。

提交 Pull Request 時說明改動前後差異，並確認你有權以本專案的 [MIT 授權](LICENSE) 提供這些內容。
