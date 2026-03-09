---
name: document-reviewer
description: 审核 Markdown 文档的格式规范、内容质量和合规性，提供修正建议或直接修正。适用于 Help Center 文档、技术文档、产品文档等。
metadata:
  version: "1.0.0"
---

# Document Reviewer Skill

全面审核 Markdown 文档质量，确保格式规范、内容准确、术语一致。

## 使用方法

```bash
/document-reviewer <file_path>
/document-reviewer <file_path> --fix  # 自动修正问题
/document-reviewer <file_path> --type=helpcenter  # 指定文档类型
/document-reviewer <file_path> --severity=p0  # 只显示严重问题
```

## 工作流程

1. **读取文档**：读取指定的 Markdown 文件
2. **格式检查**：检查 Markdown 语法和格式规范
3. **内容审查**：检查内容质量和术语一致性
4. **合规检查**：检查敏感信息和安全问题
5. **生成报告**：生成详细的审查报告
6. **修正建议**：提供具体的修正建议
7. **自动修正**：（可选）自动修正可修复的问题

## 审查维度

### 1. 格式规范（Format）

#### Markdown 语法

- **代码块闭合**：检查代码块是否正确闭合
  ```markdown
  ❌ 错误：
  ```javascript
  const x = 1;
  // 缺少闭合的 ```

  ✅ 正确：
  ```javascript
  const x = 1;
  ```
  ```

- **列表缩进**：检查列表项缩进是否正确
  ```markdown
  ❌ 错误：
  - Item 1
    - Sub item（缩进不一致）

  ✅ 正确：
  - Item 1
    - Sub item（2 或 4 空格缩进）
  ```

- **链接格式**：检查链接语法是否正确
  ```markdown
  ❌ 错误：
  [Link](url  // 缺少闭合括号

  ✅ 正确：
  [Link](url)
  ```

#### 标题层级

- **不跳级**：标题层级不应跳跃
  ```markdown
  ❌ 错误：
  # H1
  ### H3（跳过了 H2）

  ✅ 正确：
  # H1
  ## H2
  ### H3
  ```

- **唯一 H1**：文档应该只有一个 H1 标题
- **标题格式**：标题前后应有空行

#### 列表格式

- **符号统一**：同一层级使用相同的列表符号
  ```markdown
  ❌ 错误：
  - Item 1
  * Item 2（混用 - 和 *）

  ✅ 正确：
  - Item 1
  - Item 2
  ```

- **有序列表**：检查序号是否连续
- **列表间距**：列表前后应有空行

#### 代码块

- **语言标注**：代码块应标注语言
  ```markdown
  ❌ 错误：
  ```
  const x = 1;
  ```

  ✅ 正确：
  ```javascript
  const x = 1;
  ```
  ```

- **缩进一致**：代码块内缩进应一致

#### Frontmatter

- **YAML 语法**：检查 YAML 语法正确性
  ```yaml
  ❌ 错误：
  ---
  title: Test
  tags: [tag1, tag2  # 缺少闭合括号
  ---

  ✅ 正确：
  ---
  title: Test
  tags: [tag1, tag2]
  ---
  ```

- **必需字段**：检查是否包含必需字段（如 title）

#### 链接有效性

- **内部链接**：检查文档内部锚点链接是否有效
- **相对路径**：检查相对路径文件是否存在
- **外部链接**：（可选）检查外部链接是否可访问

### 2. 内容质量（Content）

#### 英文拼写和语法

- **拼写检查**：检查常见拼写错误
  ```markdown
  ❌ 错误：
  - recieve（应为 receive）
  - occured（应为 occurred）
  - seperate（应为 separate）

  ✅ 正确：
  - receive
  - occurred
  - separate
  ```

- **语法检查**：检查基本语法错误
  - 主谓一致
  - 时态一致
  - 冠词使用

#### 术语一致性

- **大小写一致**：术语大小写应保持一致
  ```markdown
  ❌ 错误：
  - customer engagement
  - Customer Engagement
  - CUSTOMER ENGAGEMENT（混用）

  ✅ 正确：
  - Customer Engagement（统一使用）
  ```

- **术语统一**：同一概念使用相同术语
  ```markdown
  ❌ 错误：
  - 用户、使用者、客户（混用）

  ✅ 正确：
  - 用户（统一使用）
  ```

#### 品牌名称规范

- **首次加粗**：产品名称首次出现应加粗
  ```markdown
  ✅ 正确：
  **ConnectNow** is a global omnichannel solution.
  ```

- **大小写正确**：品牌名称大小写应正确
  ```markdown
  ❌ 错误：connectnow, Connectnow, CONNECTNOW
  ✅ 正确：ConnectNow
  ```

#### 逻辑连贯性

- **段落衔接**：段落之间应有逻辑连接
- **信息完整**：不应有未完成的 TODO 或占位符
  ```markdown
  ❌ 错误：
  - TODO: 补充说明
  - [待补充]
  - ...（省略号表示未完成）
  ```

#### 标点符号规范

- **中英文标点**：检查中英文标点混用
  ```markdown
  ❌ 错误：
  这是一个示例。（中文句号）This is an example.（英文句号）

  ✅ 正确：
  这是一个示例。This is an example.
  ```

- **标点位置**：检查标点符号位置是否正确
- **空格使用**：中英文之间应有空格

### 3. Help Center 特定规则

基于 ConnectNow 产品文档标准：

#### 产品名称

- **首次加粗**：产品名称首次出现加粗
  ```markdown
  **ConnectNow** is a global solution.
  ```

#### 核心概念

- **关键术语加粗**：核心概念应加粗强调
  ```markdown
  **Agentic AI**, **Multi-Agent**, **Customer Engagement**
  ```

#### 数字使用

- **格式规范**：数字使用应规范
  ```markdown
  ❌ 错误：130 +, 120 +
  ✅ 正确：130+, 120+
  ```

#### 列表项

- **首字母大写**：列表项首字母应大写
  ```markdown
  ❌ 错误：
  - supports multiple channels

  ✅ 正确：
  - Supports multiple channels
  ```

#### 语气

- **专业语气**：保持专业、客观的语气
- **避免过度使用感叹号**：不要过度使用感叹号
  ```markdown
  ❌ 错误：
  This is amazing!!! Try it now!!!

  ✅ 正确：
  This is an excellent solution. Try it now.
  ```

#### 结构

- **清晰的层级**：使用清晰的标题层级
- **简洁的段落**：段落不宜过长（建议 3-5 句）
- **有效的列表**：使用列表提高可读性

### 4. 合规性检查（Compliance）

#### 敏感信息

检测以下敏感信息：

- **API 密钥**：检测 API key 模式
  ```markdown
  ❌ 危险：
  API_KEY=sk_live_abc123def456
  ```

- **密码**：检测密码字段
- **内部 URL**：检测内部系统 URL
- **邮箱地址**：检测真实邮箱地址（应使用示例邮箱）
  ```markdown
  ❌ 错误：user@company.com
  ✅ 正确：user@example.com
  ```

#### 版权声明

- **版权信息**：检查是否包含版权声明
- **许可证**：检查是否说明许可证

#### 可访问性

- **图片 alt text**：图片应有 alt 属性
  ```markdown
  ❌ 错误：
  ![](image.png)

  ✅ 正确：
  ![Product dashboard screenshot](image.png)
  ```

- **链接描述**：链接文本应有意义
  ```markdown
  ❌ 错误：
  Click [here](url)

  ✅ 正确：
  View the [installation guide](url)
  ```

#### 外部链接安全

- **HTTPS**：外部链接应使用 HTTPS
- **可信域名**：检查链接域名是否可信

## 问题严重级别

### P0（严重问题）

**必须修复**，影响文档可用性或安全性：

- Markdown 语法错误导致渲染失败
- 标题层级跳跃
- 敏感信息泄露
- 代码块未闭合
- 链接完全错误

### P1（一般问题）

**建议修复**，影响文档质量：

- 术语不一致
- 列表格式混用
- 拼写错误
- 品牌名称格式错误
- 缺少代码块语言标注

### P2（优化建议）

**可选修复**，提升文档体验：

- 建议加粗产品名称
- 建议优化段落长度
- 建议添加图片 alt text
- 建议改进链接描述

## 输出格式

### 审查报告

```markdown
# 文档审查报告

## 概览
- **文档路径**: /path/to/document.md
- **审查时间**: 2026-03-09 10:30:00
- **文档类型**: Help Center
- **问题总数**: 12 个
  - P0（严重）: 2 个
  - P1（一般）: 6 个
  - P2（建议）: 4 个

## 问题列表

### 严重问题 (P0) - 2 个

#### 1. [行 12] 标题层级跳跃
**问题**: 从 H1 直接跳到 H3，缺少 H2
**位置**:
```markdown
# Main Title
### Subsection（应该是 ## Subsection）
```
**修正建议**:
```markdown
# Main Title
## Subsection
```

#### 2. [行 25] 敏感信息
**问题**: 包含 API 密钥
**位置**:
```markdown
API_KEY=sk_live_abc123
```
**修正建议**: 移除真实 API 密钥，使用占位符
```markdown
API_KEY=your_api_key_here
```

### 一般问题 (P1) - 6 个

#### 3. [行 8] 术语不一致
**问题**: "customer engagement" vs "Customer Engagement"
**位置**:
```markdown
Line 8: customer engagement
Line 15: Customer Engagement
```
**修正建议**: 统一使用 "Customer Engagement"

#### 4. [行 15] 列表格式混用
**问题**: 混用 * 和 - 作为列表符号
**位置**:
```markdown
- Item 1
* Item 2
```
**修正建议**: 统一使用 -
```markdown
- Item 1
- Item 2
```

#### 5. [行 20] 拼写错误
**问题**: "recieve" 应为 "receive"
**修正建议**: 更正拼写

#### 6. [行 30] 品牌名称格式
**问题**: "connectnow" 应为 "ConnectNow"
**修正建议**: 使用正确的品牌名称大小写

#### 7. [行 35] 代码块缺少语言标注
**问题**: 代码块未标注语言
**位置**:
```markdown
```
const x = 1;
```
```
**修正建议**: 添加语言标注
```markdown
```javascript
const x = 1;
```
```

#### 8. [行 40] 链接格式错误
**问题**: 链接括号未闭合
**位置**:
```markdown
[Link](url
```
**修正建议**:
```markdown
[Link](url)
```

### 建议优化 (P2) - 4 个

#### 9. [行 5] 产品名称建议加粗
**建议**: 产品名称首次出现建议加粗
**位置**:
```markdown
ConnectNow is a solution.
```
**修正建议**:
```markdown
**ConnectNow** is a solution.
```

#### 10. [行 18] 图片缺少 alt text
**建议**: 添加图片描述以提高可访问性
**位置**:
```markdown
![](screenshot.png)
```
**修正建议**:
```markdown
![Dashboard screenshot](screenshot.png)
```

#### 11. [行 28] 链接描述不明确
**建议**: 使用更具描述性的链接文本
**位置**:
```markdown
Click [here](url)
```
**修正建议**:
```markdown
View the [user guide](url)
```

#### 12. [行 45] 段落过长
**建议**: 段落超过 10 句，建议拆分
**修正建议**: 将段落拆分为 2-3 个较短的段落

## 统计信息

### 问题分布
- 格式规范: 5 个
- 内容质量: 4 个
- Help Center 规则: 2 个
- 合规性: 1 个

### 文档指标
- 总行数: 150
- 标题数量: 12
- 代码块数量: 8
- 链接数量: 15
- 图片数量: 3

## 修正建议总结

### 必须修复（P0）
1. 修正标题层级跳跃（行 12）
2. 移除敏感信息（行 25）

### 建议修复（P1）
1. 统一术语大小写（行 8, 15）
2. 统一列表格式（行 15）
3. 更正拼写错误（行 20）
4. 修正品牌名称（行 30）
5. 添加代码块语言标注（行 35）
6. 修正链接格式（行 40）

### 可选优化（P2）
1. 加粗产品名称（行 5）
2. 添加图片 alt text（行 18）
3. 改进链接描述（行 28）
4. 拆分长段落（行 45）

## 下一步操作

1. 使用 `--fix` 参数自动修正可修复的问题
2. 手动审查并修正严重问题（P0）
3. 根据建议优化文档质量

---
生成时间: 2026-03-09 10:30:00
审查工具: Document Reviewer v1.0.0
```

## 使用场景

### Help Center 文档

```bash
/document-reviewer docs/helpcenter/getting-started.md --type=helpcenter
```

审查重点：
- 产品名称格式
- 核心概念加粗
- 专业语气
- 列表项首字母大写

### 技术文档

```bash
/document-reviewer docs/api/authentication.md --type=technical
```

审查重点：
- 代码块语言标注
- API 示例正确性
- 技术术语一致性

### 产品文档

```bash
/document-reviewer docs/product/features.md --type=product
```

审查重点：
- 品牌名称规范
- 功能描述清晰
- 截图 alt text

### README 文档

```bash
/document-reviewer README.md --type=readme
```

审查重点：
- 安装说明完整
- 示例代码正确
- 链接有效性

## 自动修正

使用 `--fix` 参数自动修正可修复的问题：

```bash
/document-reviewer document.md --fix
```

### 可自动修正的问题

- 列表格式统一
- 代码块语言标注（根据内容推断）
- 拼写错误（常见错误）
- 品牌名称大小写
- 标点符号规范
- 空行规范

### 需要手动修正的问题

- 标题层级跳跃（需要理解文档结构）
- 敏感信息（需要人工判断）
- 术语不一致（需要确定正确术语）
- 逻辑连贯性（需要理解内容）

## 配置选项

### 文档类型

- `helpcenter`: Help Center 文档（应用所有规则）
- `technical`: 技术文档（侧重代码和 API）
- `product`: 产品文档（侧重品牌和功能）
- `readme`: README 文档（侧重安装和使用）
- `general`: 通用 Markdown 文档（基础规则）

### 严重级别过滤

- `--severity=p0`: 只显示严重问题
- `--severity=p1`: 显示严重和一般问题
- `--severity=p2`: 显示所有问题（默认）

### 输出格式

- `--format=markdown`: Markdown 格式报告（默认）
- `--format=json`: JSON 格式报告
- `--format=summary`: 简要摘要

## 注意事项

1. **备份原文件**：使用 `--fix` 前建议备份
2. **人工审查**：自动修正后仍需人工审查
3. **上下文理解**：某些问题需要理解上下文才能修正
4. **团队规范**：根据团队规范调整审查规则
5. **持续改进**：根据反馈优化审查规则

## 参考资料

- 格式规范：`references/format-rules.md`
- 内容指南：`references/content-guidelines.md`
- Help Center 标准：`references/helpcenter-standards.md`
- 基准文档：`/Users/zhangshuaining/code/my-project/1.ConnectNow简要介绍.md`
