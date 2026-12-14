# CBAM × 台灣碳費 整合試算平台

**Integrated CBAM & Taiwan Carbon-Fee Estimator**

離線、單一 HTML 的碳成本試算工具，整合歐盟 CBAM 與台灣碳費，並支援碳費折抵連動。
An offline, single-file estimator that integrates the EU CBAM and Taiwan's carbon fee, with a carbon-price deduction linkage between them.

> ⚠️ 概算與教育用途，非合規申報依據。
> For estimation and education only — not a basis for any compliance filing.

---

## 功能 Features

**台灣碳費 Taiwan Carbon Fee**
- 範疇一＋範疇二排放、起徵門檻（K 值）、一般／優惠費率（300／100／50）
- 高碳洩漏風險路徑與係數（0.2／0.4／0.6）、含行業定義與官方連結
- 減量額度扣抵（雙層上限）、三費率對照與省費效果

**CBAM**
- 產品／國別預設值、內含排放、複雜商品前驅物累加
- CBAM 係數（2026–2034）、官方憑證價（GitHub Actions 每日比對歐盟執委會公告，有新價格自動寫入 `index.html`）、九年成本展望
- 曝險彙總表、官方預設值 CSV 匯入

**整合 Integration**
- 折抵連動：台灣等效碳價（€/tCO₂e）自動帶入 CBAM「原產國已付碳價」折抵欄
- 整合對照頁：兩系統並列與折抵流向

**共通 Common**
- 中英雙語切換、可列印／存 PDF
- 完全離線：所有計算於瀏覽器本機完成，不蒐集、不儲存、不傳送任何資料

---

## 使用 Usage

下載 `index.html`，以任意瀏覽器開啟即可；無需安裝、無需連網。
Download `index.html` and open it in any browser — no install, no internet required.

---

## 資料來源 Sources

- **台灣碳費**：環境部氣候變遷署 — 碳費收費辦法、高碳洩漏風險者審核原則、碳費徵收費率公告
- **CBAM**：Regulation (EU) 2023/956、Implementing Regulation (EU) 2025/2621

內建數值為示意值，實際費率、係數與規則以歐盟及環境部官方最新公告為準。
Built-in figures are illustrative; actual rates, coefficients and rules follow the latest official EU and MOENV notices.

---

## 免責聲明 Disclaimer

本平台為個人專案，僅供概算與教育用途，不構成法律、財稅、合規或查證意見，亦非任何合規申報之依據。內容立場與作者任職機構無關。本軟體按「現狀」提供，不附任何明示或默示之擔保。

A personal project for estimation and education only. It does not constitute legal, tax, compliance or verification advice, and is not a basis for any regulatory filing. The views are independent of the author's employer. Provided "as is", without warranty of any kind.

---

## 授權 License

MIT License — 見 [LICENSE](LICENSE)。

---

## 作者 Author

**王韜儒 Tao-Ru Wang** · ISO 14064-1 Lead Verifier
Corporate Sustainability · ESG Strategy · Policy Research
[LinkedIn](https://linkedin.com/in/wangtaoru)
