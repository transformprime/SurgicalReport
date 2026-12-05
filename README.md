# SurgicalReport
外科病例汇报自动生成工具 | v1.0.0

面向医务工作者的离线病例汇报工具，当前针对脊柱外科优化。无需安装或账号。首个正式开源版本。

## 快速开始
1. 下载 SurgicalReport.html，用桌面 Chrome 或 Edge 打开（兼容性仍需验证）。
2. 添加患者，填写病例资料，上传影像，点选格子、重框或遮盖文字。
3. 设置病例字段和 PPT 背景，核对病例后导出当前患者或整份周报。
4. 使用完整 ZIP 备份保存工作；更换设备、浏览器或版本前先备份。

支持三种背景、可选封面、字段开关、原图编辑、完整备份和独立配置备份。隐藏字段不等于脱敏；备份含原始影像且未加密。仅用于汇报整理，不用于诊断或治疗决策。

详见 [操作指南](docs/USER-GUIDE.md)、[隐私说明](PRIVACY.md)、[测试记录](tests/TEST-REPORT.md)、[发布检查](docs/RELEASE-CHECKLIST.md)。英文介绍：[English](README.en.md)。

## 许可
项目自有代码及文档采用 [MIT](LICENSE)；第三方代码保留各自许可，见 [第三方声明](THIRD_PARTY_NOTICES.md)。第三方授权覆盖仍有未确认事项。

## 作者与开发背景
项目发起者、开发者及维护者：Huanganwei ([@transformprime](https://github.com/transformprime))。项目最初旨在减轻同学反复制作临床病例汇报的负担，由个人自主发起，与 ChatGPT 协作完成设计、代码实现、迭代及文档；发起者负责临床需求、产品决策、实际测试和维护。
