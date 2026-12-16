# 原图公社包装合规审核

**YutuGs-Packaging Compliance Check**  
**版本：0.6.0-alpha（第六阶段原图证据定位、版面辅助测量与可视化报告）**

Windows独立软件优先，兼容企业局域网集中审核。GitHub Private仅用于代码管理和CI；审核数据、法规库、模型和原始包装文件均可留在企业本地。

## 第六阶段新增
- OCR文字框坐标、页码和置信度进入证据定位结构。
- 原图生成OCR框编号叠加图，报告内可查看。
- 版面测量：图像尺寸、文字框宽高、像素文字高度、中位数。
- 可选二维码解码：提取内容和坐标，不访问二维码URL。
- 肥料规则元数据增加规则ID、类型、状态、法规依据和判定边界。
- HTML可视化审核报告：审核结论、风险、法规依据、整改建议、原图定位叠加图、版面测量和二维码内容。
- 新增 `POST /api/v1/reports/html` 报告生成接口。

## 安装
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
python -m pip install -e ".[desktop,test,vision]"
# OCR模型另行安装与配置：python -m pip install -r requirements-ocr.txt
```

## 启动
```bash
uvicorn app.api.main:app --host 127.0.0.1 --port 8765
python -m app.desktop.launcher
pytest -q
```

## 关键边界
- OCR坐标与像素高度不等于印刷毫米字号或法定字号；需要原始尺寸、DPI、印刷比例及适用法规复核。
- QR解码成功不代表链接安全、内容真实或登记备案有效；本程序不访问QR链接。
- 未连接官方登记数据库时，登记/备案信息保持待核验。
- 六大行业规则仍需法规人员逐条核验；规则命中不等于违法认定，未命中也不等于合规。
- 第六阶段详情见 `docs/PHASE-6.md`。


## 第八阶段：本地多模态视觉AI

新增本地 Ollama 视觉模型适配器，默认 `qwen2.5vl:7b`，支持将包装图像与OCR文字框联合分析，提取商标/认证标志/产品画面候选及图文语义关系。接口：`GET /api/v1/vision/status`、`POST /api/v1/vision/analyze`。配置和离线部署说明见 `docs/LOCAL-MULTIMODAL-VISION.md`。不提供公网云端回退，AI观察结果不构成法规结论。

**品牌资源：** `assets/yutugs-app-icon.png` 与 `assets/yutugs-app-icon.ico` 已替换为用户最新提供的透明背景原图转换版本。


## Phase 9 — evidence-aware cross-checking

See [docs/PHASE-9.md](docs/PHASE-9.md) for visual/OCR/product-profile/record cross-checking, multi-panel context, API usage and local model setup. The desktop workbench now includes a visual review tab.
