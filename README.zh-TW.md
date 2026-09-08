<div align="center">

![Research Talk Coach：從文章到研究報告](docs/assets/social-preview.jpg)

# Research Talk Coach

**給 AI 一篇 paper，完成簡報與完整逐字稿。**

[English](README.md) · [繁體中文](README.zh-TW.md) · [使用範例](examples/quickstart.md) · [驗證範圍](docs/testing.md)

</div>

讓 AI 協助你把研究文章轉成適合聽眾的報告，尤其適合跨領域 seminar。
不只改英文，也處理證據取捨、解釋順序、圖表讀法、簡報、逐字稿與試講回饋。

## 直接從文章開始

```text
使用 $research-talk-coach，把這篇 paper 做成附完整逐字稿的簡報。
我要講 18 分鐘，不含 Q&A。對象是非本領域研究者，使用英文。
請完成 PPTX，把完整講稿放入每頁備註，另附可閱讀版本。
保留科學圖表的準確性，安排轉場、時間與相關 Q&A。
```

你不需要先寫大綱、製作初版 slides 或錄音。提供文章、聽眾、時間，以及必要的
語言或版型要求即可。只有明確說「先給規劃」時，才停在規劃。

![使用流程：文章與聽眾條件、簡報與完整講稿、可選的試講修訂](docs/assets/workflow.png)

## 會交付什麼？

| 交付 | 內容 |
|---|---|
| 簡報 | 適合聽眾的敘事、清楚的比較、可讀的科學圖表 |
| 完整逐字稿 | 每頁備註與獨立講稿，包含可口述句子、轉場和讀圖提示 |
| 時間與答辯準備 | 預估時間、停頓空間、必要 appendix 和 Q&A |
| 可選的試講修訂 | 根據錄音或轉錄，調整難懂的解釋、資訊安排與時間 |

**實際的檔案與音訊能力由使用的 AI 環境提供。** 這是指令型 skill，不內建
PowerPoint 產生器或語音辨識引擎。製作與檢查 PPTX 需要可用工具，直接判斷
聲音表現需要音訊能力。工具不足時必須說明未完成部分，不能把大綱當成成品。

## 安裝

可安裝的資料夾是 [`skills/research-talk-coach`](skills/research-talk-coach/SKILL.md)，
必須連同 `references/` 保留。載入 skill 本身不需要 API key 或 Python 套件，
但 AI 模型和外部工具可能收費。

### Codex

直接告訴 Codex：

```text
安裝這個 GitHub skill：
https://github.com/WenyuChiou/research-talk-coach/tree/main/skills/research-talk-coach
```

之後以 `$research-talk-coach` 使用。如果已有舊版或個人化版本，先比較差異，
不要直接覆寫。

### Claude Code／手動安裝

先 clone repository，再將其中的 `skills/research-talk-coach/` 複製到主機的 skill
資料夾，不要把整個 repository root 當成可載入的 skill。

- Codex bundled installer 通常使用 `~/.codex/skills/research-talk-coach/`，或自訂 `$CODEX_HOME/skills/`。
- Claude Code 使用 `~/.claude/skills/research-talk-coach/`，載入後以 `/research-talk-coach` 呼叫。
- 其他 agent 使用該主機的技能載入方式，或要求讀取 `SKILL.md` 和相關參考檔。

這是獨立 skill 套件，不代表已登錄 marketplace，也不宣稱已在所有主機完成實測。
完整安裝說明與官方來源見 [English README](README.md)。

## 試講之後

```text
使用 $research-talk-coach。這是我的試講錄音（或轉錄文字）。
請對照先前的簡報與逐字稿，找出不容易理解的地方並修改。
檢查時間，分開標示觀察到的問題和你的推論。
```

錄音與轉錄擇一即可。只有轉錄時，可以檢查內容和問答，但不能推測發音、語調或
緊張程度。私密錄音不應未經同意上傳到新服務。

## 核心原則

- 先講方法解決什麼問題，再講名稱與流程。
- 挑有意義、證據支持的發現，不只挑顯著或漂亮的結果。
- 口述概念名稱，必要定義在再次使用時提醒。
- 每頁集中完成一個理解任務，不硬性限制一頁只能一個名詞。
- 圖表要說清楚比較對象、發現與意義。
- 問例子就給例子，問好壞標準就回答判準與證據。

白話不等於改變科學意義。不顯著不代表相同，平均接近不代表分布一致，箭頭也
不會自行證明因果。

## 如何驗收？

先檢查內容、數字、備註、時間與可用的渲染結果，再請陌生聽眾復述研究問題、
比較對象、主要發現和限制。**通過程式測試不等於真人已經聽懂。**
見 [測試範圍與限制](docs/testing.md)。

## 相關專案

- [AI Research Skills](https://github.com/WenyuChiou/ai-research-skills)
- [Academic Writing Skills](https://github.com/WenyuChiou/academic-writing-skills)
- [AI Agent 學習地圖](https://github.com/WenyuChiou/awesome-agentic-ai-zh)

公開版不包含個人錄音、未發表研究材料或私人 coaching 紀錄。
歡迎提供經匿名化的問題案例與可驗證改進。

授權：[MIT](LICENSE)。[視覺素材與生成說明](docs/assets/prompts.md)。
