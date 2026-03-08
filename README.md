# md-image-guard（Markdown 本地图片失效检测）

`md-image-guard` 是一个超轻量 CLI，用来扫描 Markdown 文件中的**本地图片链接**，找出失效引用（文件不存在、路径写错、文件被移动后未更新）。

适合场景：
- 知识库/博客发布前做质量检查
- 文档仓库接入 CI，阻止失效图片进入主分支
- 大规模迁移文档目录后快速体检

---

## 1. 功能特性

- 扫描单个 `.md` 文件或整个目录下所有 `.md`
- 识别 Markdown 图片语法：`![alt](path)`
- 自动忽略外链和 data URI（`http://`、`https://`、`data:`）
- 支持文本输出和 JSON 输出（便于自动化）
- 通过退出码直接对接 CI

---

## 2. 环境要求

- Python 3.9+
- 无第三方依赖（纯标准库）

---

## 3. 快速开始

```bash
cd niche_apps/md_image_guard
python3 md_image_guard.py /path/to/docs
```

JSON 模式：

```bash
python3 md_image_guard.py /path/to/docs --json
```

---

## 4. 参数说明

```bash
python3 md_image_guard.py <path> [--json]
```

- `path`：必填，Markdown 文件路径或目录路径
- `--json`：可选，输出结构化 JSON

---

## 5. 输出与退出码

### 文本输出示例

```text
❌ 发现 2 个失效本地图片链接:
- /docs/a.md:12 -> ./imgs/demo.png
- /docs/b.md:7 -> ../assets/logo.png
```

### JSON 输出示例

```json
[
  {
    "file": "/docs/a.md",
    "line": 12,
    "image": "./imgs/demo.png",
    "resolved": "/docs/imgs/demo.png"
  }
]
```

### 退出码

- `0`：未发现失效链接
- `1`：发现失效链接

CI 推荐直接按退出码判定成功/失败。

---

## 6. 在 CI 中使用（示例）

```bash
python3 niche_apps/md_image_guard/md_image_guard.py docs/
```

如果返回 `1`，让流水线失败并提示修复。

---

## 7. 识别规则说明

- 仅检查**本地路径**图片引用
- `?query` 与 `#anchor` 会在存在性检查时被去掉
- 路径解析相对当前 Markdown 文件目录

---

## 8. 已知限制

- 当前只匹配标准 Markdown 图片语法，不解析 HTML `<img>`
- 不检查远程 URL 可访问性（只检查本地文件是否存在）

---

## 9. 后续可扩展建议

- 增加白名单/忽略路径（如历史归档目录）
- 增加 `--fix` 辅助建议（输出最可能的替代路径）
- 支持 HTML `<img src="...">` 检查
