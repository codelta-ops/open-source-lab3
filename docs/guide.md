# 使用指南

## 本地安装

使用 Python 3.11 建立虚拟环境并安装依赖：

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

## 运行单元测试

```bash
pytest -v
```

测试检查加法与乘法的正常结果、负数输入和零值输入。提交代码或创建 Pull Request 后，GitHub Actions 会在 Ubuntu 环境中重复执行相同的测试。

## 预览和构建文档

```bash
mkdocs serve
mkdocs build
```

`mkdocs serve` 用于本地预览，`mkdocs build` 将网站生成到 `site/`。向 `main` 推送 `docs/` 或 `mkdocs.yml` 的修改后，部署工作流会把该目录发布至 `gh-pages` 分支。

部署环境使用 Python 3.11。首次运行时，Actions 日志显示 Ubuntu 26.04 运行器没有 Python 3.9，因此将 `setup-python` 版本统一调整为 3.11。部署工作流文件本身的修改也会触发验证。
