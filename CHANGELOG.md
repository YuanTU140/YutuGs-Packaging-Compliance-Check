# 更新日志

## 0.5.0-alpha - 第五阶段
- 新增统一图片/PDF文档导入服务。
- 新增图片OCR文本块坐标与置信度结构。
- 新增PDF原生文本提取及扫描页逐页渲染/OCR适配。
- 新增文档检查与文档审核API。
- 增加30MB上传限制、格式校验及无OCR时的pending状态。
- 使用用户确认的纯英文新版IP图标，重新生成PNG与多尺寸Windows ICO并打包。
- 自动化测试扩展至11项。

## 0.4.0-alpha - 第四阶段
- 肥料规则草案深化：NPK结构提取、TE/中微量元素文本定位及证据待核验清单。
- 更新IP方向品牌图标及Windows打包配置。

## 0.3.0-alpha - 第三阶段
- 建立法规来源元数据与行业规则目录。
- 建立肥料行业首批规则草案。

## 0.6.0-alpha — Phase 6
- Added OCR evidence overlay images and page/block evidence coordinates.
- Added image layout measurements (pixel geometry only; not statutory font-size verdicts).
- Added optional QR payload decoding without opening links.
- Added structured fertilizer rule metadata registry and validation endpoint.
- Added visual HTML report export endpoint with evidence overlays and rule findings.
- Retained the English-only YutuGs-Packaging Compliance Check PNG/ICO brand assets.


## 0.7.0-alpha — Phase 7
- Multi-panel packaging sessions: front/back/left/right/top/bottom files are grouped and sent to a shared review task.
- Visual diagnostics: OCR box overlap, grayscale-region statistics, optional blur estimate, and non-text visual-region candidates.
- Human adjudication: confirm/reject/request-more-evidence/correct with reviewer comments, persisted in SQLite and audit log.
- PDF report export with Chinese CID font and page evidence overlays when supplied.
- Fertilizer visual-review rule metadata extended; all new visual rules remain assistive or framework-only.
- No automated trademark/certification authenticity or legal compliance decision is claimed.

## 0.8.0-alpha - Phase 8
- Added on-premises Ollama multimodal vision adapter and API.
- Added OCR-to-visual-object relation analysis and structured review questions.
- Enforced private/local model endpoint policy with no public cloud fallback.
- Replaced PNG/ICO assets with the exact latest user-supplied transparent icon artwork.

## 0.9.0-alpha — Phase 9
- Added evidence-linked cross-checking of local visual observations, OCR text, product context and supplied records.
- Added mark/certification candidate traceability and text-image relation review findings.
- Added multi-panel context retention and explicit non-authentication safeguards.
- Added `POST /api/v1/vision/cross-check`.
