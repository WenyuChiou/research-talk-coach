<div align="center">

# Research Talk Coach

**給 AI 一篇 paper，產出適合跨領域聽眾的簡報與完整逐字稿。**

[English](README.md) · [繁體中文](README.zh-TW.md) · [使用範例](examples/quickstart.md) · [驗證範圍](docs/testing.md) · 隸屬 [ai-research-skills](https://github.com/WenyuChiou/ai-research-skills)

[![Version: v1.0.0](https://img.shields.io/badge/version-v1.0.0-blue.svg)](CHANGELOG.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Package checks](https://github.com/WenyuChiou/research-talk-coach/actions/workflows/test.yml/badge.svg)](https://github.com/WenyuChiou/research-talk-coach/actions/workflows/test.yml)

</div>

可移植的 AI skill，將研究論文轉為非本領域聽眾也能聽懂的報告——涵蓋證據取捨、先備知識排序、圖表解說、完整逐字稿與可選的試講檢視。

![使用流程：文章與聽眾條件、簡報與完整講稿、可選的試講修訂](docs/assets/workflow.png)

## 使用模式

| 模式 | 觸發條件 | 交付內容 |
|---|---|---|
| **Produce** | 提供論文＋聽眾＋時間 | 完整簡報（支援工具時產出 PPTX）、每頁備註與獨立講稿、時間配置與 Q&A |
| **Plan** | 明確要求只做規劃 | 聽眾分析、主張／證據對應表、先備知識地圖與分段故事線 |
| **Edit** | 修改簡報、圖表或講稿 | 精準修訂、首次出現詞彙解說、逐句口述順稿檢查與證據界線 |
| **Review** | 試講錄音、逐字稿或問答 | 標明證據來源的診斷、具體改寫建議與練習任務 |

## 快速安裝

只需安裝獨立完整的 [`skills/research-talk-coach`](skills/research-talk-coach/SKILL.md) 資料夾（須連同 `references/` 一起保留）。

- **Codex：** 直接請 Codex 安裝：`Install the skill from https://github.com/WenyuChiou/research-talk-coach/tree/main/skills/research-talk-coach`，之後以 `$research-talk-coach` 呼叫。
- **透過 [ai-research-skills](https://github.com/WenyuChiou/ai-research-skills) 一鍵部署：** 執行 `bash scripts/deploy.sh --with-companions` 或 `.\scripts\deploy.ps1 -WithCompanions`。
- **Claude Code / Codex / Gemini / Antigravity / Cursor：** 下載後僅複製 `skills/research-talk-coach/` 至主機 skill 目錄：

```bash
git clone https://github.com/WenyuChiou/research-talk-coach.git
# 將 skills/research-talk-coach/ 複製到：
#   Claude Code:  ~/.claude/skills/research-talk-coach/      (使用 /research-talk-coach)
#   Codex:        ~/.codex/skills/research-talk-coach/       (使用 $research-talk-coach)
#   Gemini:       ~/.gemini/skills/research-talk-coach/
#   Antigravity:  ~/.agents/skills/research-talk-coach/
#   Cursor:       ~/.cursor/skills/research-talk-coach/
```

若本機已有個人設定版本，覆寫前請先比對差異。

## 複製即用提示詞

**1. 從論文產出簡報與完整講稿**
```text
使用 $research-talk-coach，根據這篇論文製作 12 分鐘英文簡報（不含 Q&A），對象為非本領域研究者。請產出 PPTX（每頁備註放入完整講稿）、另附可閱讀講稿、時間分配與預期 Q&A。
```

**2. 修訂單頁簡報、圖表或口述講稿**
```text
使用 $research-talk-coach。第 4 頁請先說明方法解決的問題再給名稱，檢查簡報與圖表是否有未解釋的專有名詞或跳號，並完整口述順讀修改後的講稿。
```

**3. 依試講錄音或逐字稿檢視**
```text
使用 $research-talk-coach。請對照這份試講錄音（或逐字稿）與先前準備的簡報講稿，找出非本領域聽眾可能斷線的地方、改寫說法、核對時間，並區分觀察事實與推論。
```

## 核心原則

- **先說用途再給名稱：** 首次出現的專有名詞或縮寫，於簡報文字、圖表標籤與講稿中皆以白話先說明作用，再帶出術語或編號。
- **嚴守證據界線：** 保留不確定性、估計方式與適用範圍；不顯著不等於相同，平均相近不等於分布一致，流程箭頭不能單獨證明因果。
- **交稿前完整口述順讀：** 講稿須逐句檢查是否自然好唸、首次聆聽即可跟上，不直接交付書面報告體長句。
- **誠實回報能力與驗證限制：** 產檔與聽音取決於主機工具，欠缺時須明確揭露；離線程式檢查不等於真人聽懂（詳見 [測試範圍與限制](docs/testing.md)）。
- **生態系搭配：** 漸進式簡報與系統架構圖請搭配 [`technical-visual-explainer`](https://github.com/WenyuChiou/technical-visual-explainer)；論文手稿撰寫與證據對齊請使用 [`academic-writing-skills`](https://github.com/WenyuChiou/academic-writing-skills)（整合於 [`ai-research-skills`](https://github.com/WenyuChiou/ai-research-skills)）。

[MIT](LICENSE) · [視覺素材說明](docs/assets/prompts.md) · [更多範例](examples/quickstart.md)
