# 第三方许可审查（发布准备）

PptxGenJS 4.0.1 本地发行 bundle 与 HTML 连续字节匹配。JSZip 3.10.1、core-js 2.6.11 有内嵌版本标识；regeneratorRuntime 有实现标识，精确版本未知。tslib 是否分发未证实。其他候选包版本未证实。JSZip 选择 MIT 分支。

以下为本地归档材料，不是完整软件物料清单或远程认证。

- `core-js-2.6.11.tgz` SHA-256: `3e5ae5eee1d4e357235c57fc60a2a0ed3538d5408f56948edfdfbfbf482581c6`
- `immediate-3.0.6.tgz` SHA-256: `98c792f39650b00818c05dcc407902034dc4092f368596b37658d44f28739d11`
- `jszip-3.10.1.tgz` SHA-256: `5117f4a2a645aeb307bf3b829c575ad58135cc97e75291e594532ab5b5b21b23`
- `lie-3.3.0.tgz` SHA-256: `2db8461cd4a10e2fc3588c8c55da34d33465ff81cc19c72416bbcaec7ee6a36e`
- `pako-1.0.11.tgz` SHA-256: `0d4028dc0352a740c30cbfd772917f2744986d42bfa0b06ec7642bffe7ad3941`
- `pptxgenjs-4.0.1.tgz` SHA-256: `305e8870cc03c4402efb99d4a62cb73f611af64998b8988915d6c65b7fe7a5f0`
- `regenerator-runtime-0.13.11.tgz` SHA-256: `96a0a849ceb83d2cd717d775dc60ddb7c2384564f76a75d0d1e6849af04c2b8c`
- `setimmediate-1.0.5.tgz` SHA-256: `5cb9fc22698364ed42c02d6aa3dc50ffeafa68452ae84699672e3dfd74922c9e`
- `tslib-2.8.1.tgz` SHA-256: `66f635d5eeabae44807534976913a102cf615b9a045368359c9f79ae6ee2119e`

原始许可文件见 licenses/；逐份检查 HTML 内文本（忽略换行差异）：
- core-js-2.6.11-LICENSE: 原文匹配
- immediate-3.0.6-LICENSE.txt: 原文匹配
- jszip-3.10.1-LICENSE.markdown: 原文匹配
- lie-3.3.0-license.md: 原文匹配
- pako-1.0.11-LICENSE: 原文匹配
- pptxgenjs-4.0.1-LICENSE: 原文匹配
- regenerator-runtime-0.13.11-LICENSE: 原文匹配
- setimmediate-1.0.5-LICENSE.txt: 原文匹配
- tslib-2.8.1-CopyrightNotice.txt: 原文匹配
- tslib-2.8.1-LICENSE.txt: 原文匹配

历史审查状态：当时完整模块来源与授权覆盖未确认。
HTML SHA-256: `e0afaaabad4b3620cc89b6ae8f1ec0867cbfe859fd98a143fbd8c111c4a005c9`

## Babel polyfill 补充核验

- 候选发行包 @babel/polyfill 7.12.1，MIT；原始许可已归档并嵌入 HTML。
- 上游预置文件 99298 字节，候选发行文件 99276 字节，内容不同；均有 core-js 2.6.11 标识。精确 Babel 版本未确认。
- 候选包 SHA-256: `f6278ae18075a16e1749f308a9daf60b67028df8b8782d21a8ed8b9f9a207710`
- 当前 HTML SHA-256: `abf33c0263043a60747feb1c3e9c2367654a84ed37067d9c8059470ab5f777c5`
- 仅新增许可注释，移除后与上一版本逐字节一致。未重新运行浏览器测试。该记录对应历史内部审查包。

## v1.0.0 发布决定

2026-12-05 发起者批准 MIT 授权及制作正式发布包，接受已披露的剩余不确定性。MIT 仅适用于有权授权的项目代码及文档。第三方许可证原样保留；候选版本不等于实际版本。未完成完整授权覆盖认证，未重新构建上游，未上传 GitHub。

正式版 HTML SHA-256: `25ccc9a80437d0b31e0b2b884c6de71d83faf8b075ed0627f6e32b4a3c73f6c2`
