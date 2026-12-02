# 关于本项目

实验项目由两个可独立验证的部分组成。`calculator.py` 提供加法和乘法，`test_calculator.py` 检查正数、负数与零。`.github/workflows/ci.yml` 在每次推送和 Pull Request 上执行这些测试。

文档部分由 `docs/`、`mkdocs.yml` 和 `.github/workflows/deploy.yml` 组成。MkDocs 根据导航配置把 Markdown 页面转换为静态 HTML，GitHub Actions 再将生成结果发布到 Pages。

## 为什么分开测试与部署

测试工作流反馈代码是否满足函数行为，文档工作流负责生成和发布站点。分开后，单元测试可以在代码审查阶段快速运行，文档发布只会在文档或站点配置变化时触发。
