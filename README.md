# 开源项目协作概览

本仓库用于完成开源软件设计与开发实验三，包含 Python 单元测试、GitHub Actions 自动化验证，以及由 MkDocs 生成并部署到 GitHub Pages 的技术文档。

## 项目内容

- `calculator.py` 实现加法和乘法。
- `test_calculator.py` 使用 pytest 检查正常输入、负数和零。
- `.github/workflows/ci.yml` 在推送和 Pull Request 时运行单元测试。
- `docs/` 保存 MkDocs 网站的首页、项目说明、使用指南和 API 参考。
- `.github/workflows/deploy.yml` 在主分支文档变更后构建站点并发布到 `gh-pages`。

## 本地运行

```bash
python -m pip install -r requirements.txt
pytest -v
mkdocs serve
```

构建静态站点时运行 `mkdocs build`，生成文件保存在 `site/`。

## 远程仓库

- GitHub: https://github.com/codelta-ops/open-source-lab3
- Gitee: https://gitee.com/coderta/open-source-lab3
- GitHub Pages: https://codelta-ops.github.io/open-source-lab3/

GitHub 与 Gitee 镜像同一份项目文件。自动测试和 Pages 部署由 GitHub Actions 执行。

## 协作流程

讨论变更后再开始实现，并在每个阶段同步进展。维护者核对关联 Issue、验证步骤和 Pull Request 审批记录。

提交前检查是否已有对应 Issue，并在变更说明中写明原因和验证方法。
