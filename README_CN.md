# Daily-ArXiv-Assistant

[English](README.md) | 简体中文

按你的研究方向筛选每天的 arXiv 新论文，并在同一个静态网站发布论文日报和 AI 新闻摘要。

选好 arXiv 分类，写下你关注的课题，程序就会按相关性和新颖性给新论文打分。新闻摘要从实验室博客、模型平台、GitHub 等来源收集报道，把讲同一件事的报道放在一起。[阅读日报](https://daizedong.github.io/Daily-ArXiv-Assistant/)

2026 年 9 月 29 日，程序扫描了 403 篇论文，选出 12 篇。[查看当天的论文日报](https://github.com/DaizeDong/Daily-ArXiv-Assistant/blob/auto_update/out/md/2026-09/2026-09-29-latest.md)

## 相关工具

| 工具 | 用法 |
| --- | --- |
| Daily-ArXiv-Assistant | 在同一个网站阅读按课题筛选的论文和当天的 AI 新闻。 |
| [GPT Paper Assistant](https://github.com/tatsu-lab/gpt_paper_assistant)（上游项目） | 按课题或作者筛选论文，在 GitHub Pages 或 Slack 阅读。 |
| [arxiv-sanity-lite](https://github.com/karpathy/arxiv-sanity-lite) | 给喜欢的论文打标签，再按摘要相似度查找其他论文。 |

## 本地运行

1. 在仓库根目录运行 `python -m pip install -r requirements.txt`。本地用模型给论文打分时，可以使用 llmcall 或已登录的 `claude` 命令行工具，无需模型 API 密钥。
2. 将 `configs/templates/` 下的 `config.template.ini` 和 `hotspot.template.ini` 分别复制到 `configs/config.ini` 和 `configs/hotspot.ini`。在前者的 `arxiv_category` 中填入要跟踪的分类。
3. 在 `prompts/paper/paper_topics.txt` 写下要保留和排除的课题。如需按作者筛选，把 `configs/templates/authors.template.txt` 复制到 `configs/authors.txt`，填入作者信息并启用 `run_author_match`。
4. 运行 `python main.py` 生成论文日报，或运行 `python scripts/generate_daily_hotspots.py` 生成新闻摘要。

定时发布和历史补跑见[部署指南](docs/SETUP.md)。新闻来源和排序方法见[每日 AI 热点说明](docs/DAILY_AI_HOTSPOTS.md)。
