# Markdown 格式规范

## 概述

本文档定义了 Markdown 文档的格式规范，确保文档具有良好的可读性和一致性。

## 基础语法规范

### 标题

#### 规则

1. **唯一 H1**：每个文档只应有一个 H1 标题
2. **不跳级**：标题层级不应跳跃（H1 → H2 → H3）
3. **空行分隔**：标题前后应有空行
4. **ATX 风格**：使用 `#` 而不是下划线风格

#### 示例

```markdown
✅ 正确：
# 主标题

## 二级标题

### 三级标题

内容...

❌ 错误：
# 主标题
### 三级标题（跳过了 H2）

## 二级标题（没有空行）
内容...
```

### 段落

#### 规则

1. **空行分隔**：段落之间用空行分隔
2. **不使用多个空行**：段落间只用一个空行
3. **行宽限制**：建议每行不超过 80-100 字符（可选）

#### 示例

```markdown
✅ 正确：
这是第一段内容。

这是第二段内容。

❌ 错误：
这是第一段内容。


这是第二段内容。（多个空行）
```

### 列表

#### 无序列表

**规则**：
1. **符号统一**：同一层级使用相同符号（`-`、`*` 或 `+`）
2. **缩进一致**：子列表缩进 2 或 4 个空格
3. **空行分隔**：列表前后有空行
4. **列表项内容**：多行内容应对齐

**示例**：
```markdown
✅ 正确：
- Item 1
- Item 2
  - Sub item 2.1
  - Sub item 2.2
- Item 3

❌ 错误：
- Item 1
* Item 2（混用符号）
  - Sub item 2.1
   - Sub item 2.2（缩进不一致）
```

#### 有序列表

**规则**：
1. **序号连续**：序号应连续（1, 2, 3...）
2. **或全用 1**：或全部使用 `1.`（自动编号）
3. **缩进一致**：子列表缩进对齐

**示例**：
```markdown
✅ 正确（连续序号）：
1. First item
2. Second item
3. Third item

✅ 正确（全用 1）：
1. First item
1. Second item
1. Third item

❌ 错误：
1. First item
3. Third item（跳过了 2）
```

### 代码

#### 行内代码

**规则**：
1. **使用反引号**：用单个反引号包裹
2. **不滥用**：只用于代码、命令、文件名等

**示例**：
```markdown
✅ 正确：
使用 `npm install` 安装依赖。
编辑 `package.json` 文件。

❌ 错误：
使用 `安装` 命令。（不应该用于普通文字）
```

#### 代码块

**规则**：
1. **语言标注**：必须标注语言
2. **正确闭合**：三个反引号闭合
3. **空行分隔**：代码块前后有空行
4. **缩进一致**：代码块内缩进一致

**示例**：
```markdown
✅ 正确：

```javascript
const greeting = 'Hello';
console.log(greeting);
```

❌ 错误：

```
const greeting = 'Hello';（没有语言标注）
```

```javascript
const greeting = 'Hello';
（没有闭合）
```

### 链接

#### 行内链接

**规则**：
1. **完整格式**：`[文本](URL)`
2. **有意义的文本**：链接文本应有意义
3. **URL 编码**：特殊字符应编码

**示例**：
```markdown
✅ 正确：
查看[安装指南](https://example.com/install)了解详情。

❌ 错误：
点击[这里](https://example.com)。（"这里"无意义）
[Link](url（括号未闭合）
```

#### 引用链接

**规则**：
1. **定义在底部**：引用定义放在文档底部
2. **有意义的标识**：使用有意义的引用标识

**示例**：
```markdown
✅ 正确：
查看[安装指南][install-guide]了解详情。

[install-guide]: https://example.com/install
```

### 图片

#### 规则

1. **Alt 文本**：必须提供 alt 文本
2. **有意义的描述**：alt 文本应描述图片内容
3. **相对路径**：优先使用相对路径

**示例**：
```markdown
✅ 正确：
![Dashboard screenshot showing user statistics](./images/dashboard.png)

❌ 错误：
![](./images/dashboard.png)（缺少 alt 文本）
![image](./images/dashboard.png)（alt 文本无意义）
```

### 引用

#### 规则

1. **使用 `>`**：每行以 `>` 开头
2. **空行分隔**：引用前后有空行
3. **嵌套引用**：使用 `>>` 嵌套

**示例**：
```markdown
✅ 正确：

> This is a quote.
> It can span multiple lines.

❌ 错误：
>This is a quote.（> 后缺少空格）
```

### 表格

#### 规则

1. **对齐标记**：使用 `:` 标记对齐方式
2. **列宽一致**：建议列宽对齐（可选）
3. **空行分隔**：表格前后有空行

**示例**：
```markdown
✅ 正确：

| 列1 | 列2 | 列3 |
|-----|:---:|----:|
| 左对齐 | 居中 | 右对齐 |
| A | B | C |

❌ 错误：
| 列1 | 列2 |
| A | B | C |（列数不一致）
```

### 水平线

#### 规则

1. **使用三个或更多**：`---`、`***` 或 `___`
2. **独立一行**：水平线独立成行
3. **空行分隔**：前后有空行

**示例**：
```markdown
✅ 正确：

---

❌ 错误：
--（少于三个）
```

## Frontmatter 规范

### YAML Frontmatter

#### 规则

1. **三个短横线**：使用 `---` 包裹
2. **YAML 语法**：遵循 YAML 语法规范
3. **必需字段**：包含必需字段（如 title）
4. **字段顺序**：建议按固定顺序排列

**示例**：
```markdown
✅ 正确：
---
title: Getting Started
description: A guide to get started
author: John Doe
date: 2026-03-09
tags: [guide, tutorial]
---

❌ 错误：
---
title: Getting Started
tags: [guide, tutorial（缺少闭合括号）
---
```

### 常用字段

| 字段 | 类型 | 必需 | 说明 |
|------|------|------|------|
| title | string | 是 | 文档标题 |
| description | string | 否 | 文档描述 |
| author | string | 否 | 作者 |
| date | date | 否 | 日期 |
| tags | array | 否 | 标签 |
| slug | string | 否 | URL slug |
| sidebar_position | number | 否 | 侧边栏位置 |

## 空行规范

### 何时使用空行

1. **标题前后**：标题前后各一个空行
2. **段落之间**：段落之间一个空行
3. **列表前后**：列表前后各一个空行
4. **代码块前后**：代码块前后各一个空行
5. **引用前后**：引用前后各一个空行
6. **表格前后**：表格前后各一个空行

### 何时不使用空行

1. **列表项之间**：紧凑列表项之间不用空行
2. **表格行之间**：表格行之间不用空行
3. **代码块内部**：代码块内部根据代码逻辑决定

## 缩进规范

### 规则

1. **使用空格**：使用空格而不是 Tab
2. **2 或 4 空格**：统一使用 2 或 4 个空格
3. **列表缩进**：子列表缩进与父列表对齐

**示例**：
```markdown
✅ 正确（2 空格）：
- Item 1
  - Sub item 1.1
  - Sub item 1.2

✅ 正确（4 空格）：
- Item 1
    - Sub item 1.1
    - Sub item 1.2

❌ 错误：
- Item 1
   - Sub item 1.1（3 空格，不一致）
```

## 特殊字符

### 转义字符

需要转义的字符：`\`、`` ` ``、`*`、`_`、`{}`、`[]`、`()`、`#`、`+`、`-`、`.`、`!`

**示例**：
```markdown
✅ 正确：
使用 \* 表示星号。
使用 \# 表示井号。

❌ 错误：
使用 * 表示星号。（会被解析为强调）
```

### HTML 实体

某些特殊字符可以使用 HTML 实体：

| 字符 | HTML 实体 |
|------|-----------|
| < | `&lt;` |
| > | `&gt;` |
| & | `&amp;` |
| " | `&quot;` |
| ' | `&apos;` |

## 文件命名

### 规则

1. **小写字母**：使用小写字母
2. **连字符分隔**：使用连字符 `-` 分隔单词
3. **有意义的名称**：文件名应有意义
4. **扩展名**：使用 `.md` 扩展名

**示例**：
```
✅ 正确：
getting-started.md
api-reference.md
user-guide.md

❌ 错误：
GettingStarted.md（使用大写）
getting_started.md（使用下划线）
guide.md（名称太泛）
```

## 常见错误

### 1. 标题层级跳跃

```markdown
❌ 错误：
# H1
### H3（跳过了 H2）

✅ 正确：
# H1
## H2
### H3
```

### 2. 列表符号混用

```markdown
❌ 错误：
- Item 1
* Item 2
+ Item 3

✅ 正确：
- Item 1
- Item 2
- Item 3
```

### 3. 代码块未闭合

```markdown
❌ 错误：
```javascript
const x = 1;

✅ 正确：
```javascript
const x = 1;
```
```

### 4. 链接格式错误

```markdown
❌ 错误：
[Link](url
[Link] (url)

✅ 正确：
[Link](url)
```

### 5. 缺少空行

```markdown
❌ 错误：
# Title
Content starts here.

✅ 正确：
# Title

Content starts here.
```

## 工具推荐

### Linter

- **markdownlint**：Markdown 格式检查工具
- **remark-lint**：可配置的 Markdown linter

### 编辑器

- **VS Code**：配合 Markdown 插件
- **Typora**：所见即所得编辑器
- **Obsidian**：知识管理工具

### 在线工具

- **Markdown Table Generator**：表格生成器
- **Markdown Preview**：在线预览工具

## 参考资料

- [CommonMark Spec](https://commonmark.org/)
- [GitHub Flavored Markdown](https://github.github.com/gfm/)
- [Markdown Guide](https://www.markdownguide.org/)
