# SurgicalReport 第三方许可证专项审查记录

审查日期：2026-12-05。基线：v1.0.0-rc.1。状态：未完成，不构成发布授权。

## 实际文件证据

- SurgicalReport.html SHA-256: `cabaaf18c50ed1f6903436670857434e7188fed014b5196e7e33fffd44f69547`
- 内嵌第三方 script 文本（UTF-8）SHA-256: `bfd823006e0307f24343e9087e4ecc6f8dcc3ff4b5298112d3c25884b567e655`
- PptxGenJS 4.0.1：版本注释及 MIT 声明（Brent Ely 2015–2022）。上游：https://github.com/gitbrent/PptxGenJS
- JSZip 3.10.1：内嵌版本字段；上游双许可，拟选 MIT：https://github.com/Stuk/jszip/blob/main/LICENSE.markdown
- core-js 2.6.11：内嵌版本模块及 2019 Denis Pushkarev 标识。MIT；需获取对应版本许可证：https://github.com/zloirock/core-js/tree/v2.6.11
- pako：内嵌模块及 deflateInfo/inflateInfo 标识；版本未确认，需核对 MIT/zlib 声明：https://github.com/nodeca/pako
- lie、immediate、setimmediate、readable-stream 及辅助模块：候选传递依赖，实际打包范围及版本待核对。JSZip 依赖参考：https://chromium.googlesource.com/external/github.com/Stuk/jszip/+/5adef3600e7d9894096e4582e78e71d730639f96/package-lock.json

## 未完成事项

1. npm 官方发行包下载失败（DNS 无法解析 registry.npmjs.org）。尚未完成字节比对、源映射检查、完整传递依赖清单及对应版权文本收集。
2. 在联网环境执行 `npm pack pptxgenjs@4.0.1`，检查包内 dist/pptxgen.bundle.js、源映射及 LICENSE；比对内嵌脚本，解释任何差异。依据源映射和发行包实际模块确认依赖版本，而非仅凭 semver 范围推定。
3. 收集所有实际分发模块的完整许可及版权声明，并在独立 HTML 中保留必要声明，仓库同步保存。未完成前不得将此记录当作完整 THIRD_PARTY_NOTICES。
4. 确认自有代码权属、单位及合作方授权、公开署名。MIT 草案暂不生效。

本次没有修改软件代码，没有上传 GitHub，没有宣布正式发布。
