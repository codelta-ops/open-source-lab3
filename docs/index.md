# 开源项目协作实验

本项目用一个简单的 Python 计算器演示自动化测试，并用 MkDocs 将项目说明构建成可浏览的技术文档。

## 两条自动化流程

代码推送或 Pull Request 会触发 GitHub Actions 运行 pytest。文档提交到 `main` 后，另一个工作流安装 MkDocs Material、构建静态文件，并将 `site/` 发布到 `gh-pages`。

## 页面导航

- [关于本项目](about.md)
- [使用指南](guide.md)
- [API 参考](api.md)
