# ICE4301 媒体智能高级专题 · DrugCoding

2026 年 12 月 25 日课程汇报《面向药物发现的大语言模型智能体关键技术与应用研究》。本组以 [DrugCoding](https://arxiv.org/abs/2611.13651v2) 为例，讨论多个智能体如何交接计算任务，以及系统如何为每一步选择可用的专业模型。

## 恢复放映稿

在仓库根目录执行。第一步需要含 XeLaTeX 和 latexmk 的 TeX Live。导出 PowerPoint 还需要 Poppler 的 `pdftoppm` 和 `uv`。

```sh
latexmk -xelatex -outdir=build main.tex
uv run scripts/powerpoint.py
```

第一步生成 `build/main.pdf`。第二步将每页转成整页图片，把[讲稿](notes/DrugCoding-汇报讲稿.md)按独立一行的 `---` 分段写入演讲者备注。打开 `build/DrugCoding-汇报.pptx`，应有 12 页，第 9 页显示静态流程图，第 10 页的备注对应会话通过率对比表。

## 还原第 9 页课堂演示

视频与截图均留在仓库外。拿到原片后，按下表顺序拼接两段画面，去掉音轨，最后一帧再停留 0.96 秒，成片共 22 秒。

| 片段 | 原片起点（秒） | 原片终点（秒） |
| --- | ---: | ---: |
| 智能体交接与筛选 | 33.24 | 49.88 |
| 三维结果展示 | 60.64 | 65.04 |

在本地 PowerPoint 中，用成片替换第 9 页的整页图片，设置为单击播放，封面取原片第 38.30 秒。课堂版第 9、10 页的口播和翻页提示可用 `git show c9c3fe5:notes/DrugCoding-汇报讲稿.md` 查看。含视频的放映稿留在 `build/` 或仓库外。

## 修改内容

- **改文字或版式**　从 [main.tex](main.tex) 查各章节的加载顺序，修改 [slides/](slides/) 下的源文件。调整页序时同步调整讲稿分段。
- **改图**　第 3 页用[系统架构画布](figures/DrugCoding-architecture.tldraw)，第 6 页用[局部重试画布](figures/DrugCoding-recovery.tldraw)。[流程图画布](figures/DrugCoding-flows.tldraw)的六页依次对应第 2、4、5、7、8、12 页，第 9 页复用第 2 页的图。将修改的画布页导出到 [figures/svg/](figures/svg/)，用 Inkscape 将文字转为路径并更新 [figures/pdf/](figures/pdf/) 中的同名 PDF。Beamer 直接读取 PDF。
- **核对第 10、11 页数据**　查 DrugCoding 论文的表 2、表 4 和图 3a。第 10 页比较七种配置的平均通过率，第 11 页的 6.24 个百分点是单一配置下的最大消融增益。
