# Help Center 文档标准

## 概述

本文档定义了 Help Center 文档的特定标准，基于 ConnectNow 产品文档的最佳实践。

## 基准文档

参考文档：`/Users/zhangshuaining/code/my-project/1.ConnectNow简要介绍.md`

## 文档结构

### Frontmatter

**必需字段**：
```yaml
---
id: unique-id
slug: /path
title: Document Title
sidebar_position: 1
---
```

**字段说明**：
- `id`: 唯一标识符（kebab-case）
- `slug`: URL 路径
- `title`: 文档标题
- `sidebar_position`: 侧边栏排序位置

### 标题层级

**规则**：
1. **H1 作为主标题**：文档主标题使用 H1
2. **H2 作为主要章节**：主要章节使用 H2
3. **H3 作为子章节**：子章节使用 H3
4. **不超过 H4**：避免使用过深的层级

**示例**（基于 ConnectNow 文档）：
```markdown
# ConnectNow Product Overview

## What is ConnectNow?

## Core Advantages

## Core Features

### 1. Omnichannel Unified Access

### 2. Agentic AI System

### 3. AIGC Knowledge Base
```

## 产品名称规范

### 主产品名称

**规则**：
1. **首次加粗**：产品名称首次出现必须加粗
2. **正确大小写**：使用正确的大小写格式
3. **完整名称**：首次使用完整名称

**示例**：
```markdown
✅ 正确：
**ConnectNow** is a global **Omnichannel AIGC Intelligent Customer Engagement Solution**.

❌ 错误：
ConnectNow is a solution.（首次未加粗）
connectnow is a solution.（大小写错误）
CN is a solution.（使用缩写）
```

### 子产品/功能名称

**规则**：
1. **首次加粗**：重要功能名称首次出现加粗
2. **保持一致**：后续使用保持一致

**示例**（基于 ConnectNow）：
```markdown
✅ 正确：
**CoCo**, ConnectNow's built-in **Agent Copilot**, is a powerful partner.

Later: CoCo provides real-time translation.
```

## 核心概念规范

### 关键术语加粗

**规则**：核心技术概念和关键术语应加粗强调。

**示例**（基于 ConnectNow）：
```markdown
✅ 正确：
- **Agentic AI**
- **Multi-Agent**
- **Customer Engagement**
- **Omnichannel**
- **AIGC**
- **RAG** (Retrieval-Augmented Generation)

❌ 错误：
- Agentic AI（未加粗）
- multi-agent（大小写错误）
```

### 术语一致性

**规则**：同一概念使用相同的术语和大小写。

**ConnectNow 标准术语**：

| 概念 | 标准术语 | 错误示例 |
|------|----------|----------|
| 客户互动 | Customer Engagement | customer engagement, Customer engagement |
| 智能客服 | Agentic AI | agentic ai, AI Agent |
| 多智能体 | Multi-Agent | multi-agent, MultiAgent |
| 全渠道 | Omnichannel | omni-channel, Omni-channel |
| 知识库 | Knowledge Base | knowledge base, KB |
| 人工客服 | Agent | agent, human agent |
| AI 助手 | Agent Copilot | agent copilot, AI Copilot |

## 数字和数据规范

### 数字格式

**规则**：
1. **使用 + 号表示"以上"**：数字后紧跟 + 号，无空格
2. **使用阿拉伯数字**：统一使用阿拉伯数字

**示例**（基于 ConnectNow）：
```markdown
✅ 正确：
- 130+ languages
- 120+ countries/regions
- 20+ communication channels

❌ 错误：
- 130 + languages（多余空格）
- 130 plus languages（使用文字）
- one hundred thirty languages（使用文字）
```

### 范围表示

**规则**：使用连字符表示范围。

```markdown
✅ 正确：
- 10-20 users
- 3-5 business days

❌ 错误：
- 10 - 20 users（多余空格）
- 10 to 20 users（使用文字）
```

## 列表规范

### 列表项格式

**规则**：
1. **首字母大写**：列表项首字母必须大写
2. **不加句号**：列表项结尾不加句号（除非是完整句子）
3. **格式一致**：同级列表项格式保持一致

**示例**（基于 ConnectNow）：
```markdown
✅ 正确：
- **Global Coverage**: Supports access in **130+** languages
- **Agentic AI Native**: Based on an advanced **Multi-Agent** architecture

❌ 错误：
- global coverage: supports access（首字母未大写）
- **Global Coverage**: Supports access in **130+** languages.（多余句号）
```

### 嵌套列表

**规则**：
1. **缩进一致**：使用 4 个空格缩进
2. **符号统一**：同级使用相同符号

**示例**（基于 ConnectNow）：
```markdown
✅ 正确：
### 1. Omnichannel Unified Access
*   **Channel Coverage**: Supports Phone, Email, Web/App Live Chat
*   **Unified Management**: Regardless of the channel, inquiries automatically generate tickets

❌ 错误：
### 1. Omnichannel Unified Access
*   **Channel Coverage**: Supports Phone, Email
  *   Sub item（缩进不一致）
```

## 描述性内容规范

### 产品描述

**规则**：
1. **开门见山**：直接说明产品是什么
2. **突出价值**：强调产品价值和优势
3. **专业语气**：保持专业、客观的语气

**示例**（基于 ConnectNow）：
```markdown
✅ 正确：
**ConnectNow** is a global **Omnichannel AIGC Intelligent Customer Engagement Solution**.

Leveraging Generative AI technology, we are dedicated to providing precise and reliable **Intelligent Customer Engagement** support for global enterprises and organizations.

❌ 错误：
ConnectNow is a great product that does many things!（不专业）
This is ConnectNow.（不够描述性）
```

### 功能描述

**规则**：
1. **功能标题**：使用数字编号 + 功能名称
2. **简短介绍**：一句话概括功能
3. **详细说明**：使用列表展开说明

**示例**（基于 ConnectNow）：
```markdown
✅ 正确：
### 1. Omnichannel Unified Access
Say goodbye to the hassle of switching between multiple systems. ConnectNow allows enterprises to centrally manage **Customer Engagement** from around the world in a unified workspace.
*   **Channel Coverage**: Supports Phone, Email, Web/App Live Chat
*   **Unified Management**: Regardless of the channel, inquiries automatically generate tickets

❌ 错误：
### Omnichannel（缺少编号）
This feature is good.（不够详细）
```

## 技术术语规范

### 缩写

**规则**：
1. **首次使用给出全称**：首次使用缩写时给出全称
2. **括号说明**：使用括号说明缩写

**示例**（基于 ConnectNow）：
```markdown
✅ 正确：
Utilize RAG (Retrieval-Augmented Generation) technology to easily build an enterprise-exclusive intelligent brain.

Later: The RAG system provides...

❌ 错误：
Utilize RAG technology...（首次未说明全称）
```

### 技术名词

**规则**：使用标准的技术名词大小写。

**ConnectNow 常用技术术语**：

| 术语 | 正确 | 错误 |
|------|------|------|
| AI | AI | ai, Ai |
| AIGC | AIGC | aigc, Aigc |
| RAG | RAG | rag, Rag |
| LLM | LLM | llm, Llm |
| OCR | OCR | ocr, Ocr |
| VOC | VOC | voc, Voc |
| API | API | api, Api |

## 语气和风格

### 专业语气

**规则**：
1. **客观描述**：使用客观、专业的语言
2. **避免夸张**：不使用过度夸张的词汇
3. **适度使用感叹号**：谨慎使用感叹号

**示例**（基于 ConnectNow）：
```markdown
✅ 正确：
ConnectNow possesses powerful **Agentic AI** capabilities based on a Multi-Agent architecture, providing customers with a human-like interaction experience.

❌ 错误：
ConnectNow has the most amazing and incredible AI capabilities ever!!!
```

### 面向用户

**规则**：
1. **用户视角**：从用户角度描述功能
2. **价值导向**：强调用户能获得的价值
3. **清晰明了**：使用简单易懂的语言

**示例**（基于 ConnectNow）：
```markdown
✅ 正确：
Say goodbye to the hassle of switching between multiple systems. ConnectNow allows enterprises to centrally manage **Customer Engagement** from around the world in a unified workspace.

❌ 错误：
The system implements a unified management architecture.（技术视角）
```

## 特殊格式规范

### 引用和强调

**规则**：
1. **加粗**：用于产品名称、核心概念、关键术语
2. **斜体**：用于强调或引用（谨慎使用）
3. **代码**：用于技术术语、命令、代码

**示例**：
```markdown
✅ 正确：
**ConnectNow** supports `API` integration.
The **Multi-Agent** architecture ensures controllability.

❌ 错误：
*ConnectNow* supports API integration.（不要用斜体表示产品名称）
```

### 链接

**规则**：
1. **有意义的文本**：链接文本应描述目标
2. **外部链接**：外部链接应使用 HTTPS
3. **内部链接**：内部链接使用相对路径

**示例**：
```markdown
✅ 正确：
Learn more about [API authentication](/docs/api/auth).
Visit the [official website](https://example.com).

❌ 错误：
Click [here](/docs/api/auth).（链接文本无意义）
```

## 图片和媒体

### 图片使用

**规则**：
1. **Alt 文本**：必须提供描述性的 alt 文本
2. **清晰度**：图片应清晰可读
3. **大小适当**：图片大小应适当（建议 < 500KB）

**示例**：
```markdown
✅ 正确：
![ConnectNow dashboard showing omnichannel conversation management](./images/dashboard.png)

❌ 错误：
![](./images/dashboard.png)（缺少 alt 文本）
![dashboard](./images/dashboard.png)（alt 文本不够描述性）
```

### 截图规范

**规则**：
1. **高质量**：使用高分辨率截图
2. **标注清晰**：必要时添加标注
3. **隐私保护**：隐藏敏感信息

## 常见模式

### 产品介绍模式

**结构**：
1. **What is X?**：产品定义
2. **Core Advantages**：核心优势
3. **Core Features**：核心功能

**示例**（基于 ConnectNow）：
```markdown
# ConnectNow Product Overview

## What is ConnectNow?

**ConnectNow** is a global **Omnichannel AIGC Intelligent Customer Engagement Solution**.

## Core Advantages

ConnectNow is designed from the ground up for **Globalization** and **Intelligence**:

*   **Global Coverage**: Supports access in **130+** languages
*   **Agentic AI Native**: Based on an advanced **Multi-Agent** architecture

## Core Features

### 1. Omnichannel Unified Access
### 2. Agentic AI System
### 3. AIGC Knowledge Base
```

### 功能说明模式

**结构**：
1. **功能标题**：编号 + 功能名称
2. **简短介绍**：一句话概括
3. **详细说明**：使用列表展开

**示例**（基于 ConnectNow）：
```markdown
### 1. Omnichannel Unified Access
Say goodbye to the hassle of switching between multiple systems.
*   **Channel Coverage**: Supports Phone, Email, Web/App Live Chat
*   **Unified Management**: Regardless of the channel, inquiries automatically generate tickets
```

## 检查清单

### 格式检查

- [ ] Frontmatter 包含所有必需字段
- [ ] 标题层级正确（H1 → H2 → H3）
- [ ] 列表项首字母大写
- [ ] 代码块有语言标注

### 内容检查

- [ ] 产品名称首次出现加粗
- [ ] 核心概念加粗强调
- [ ] 术语大小写一致
- [ ] 数字格式正确（130+ 而非 130 +）
- [ ] 缩写首次使用给出全称

### 语气检查

- [ ] 保持专业语气
- [ ] 避免过度使用感叹号
- [ ] 从用户视角描述功能
- [ ] 语言简洁明了

### 可访问性检查

- [ ] 图片有 alt 文本
- [ ] 链接文本有意义
- [ ] 表格有表头
- [ ] 颜色对比度足够

## 参考示例

### 完整示例

参考 `/Users/zhangshuaining/code/my-project/1.ConnectNow简要介绍.md` 作为标准示例。

### 关键要点

1. **产品名称首次加粗**：**ConnectNow**
2. **核心概念加粗**：**Agentic AI**, **Multi-Agent**, **Customer Engagement**
3. **数字格式**：130+, 120+, 20+
4. **列表项首字母大写**：Supports, Integrates, Provides
5. **专业语气**：客观、清晰、价值导向

## 工具推荐

### 检查工具

- **markdownlint**：Markdown 格式检查
- **Vale**：术语一致性检查
- **Grammarly**：英文拼写和语法检查

### 编辑器

- **VS Code**：配合 Markdown 插件
- **Typora**：所见即所得编辑器

## 更新记录

- 2026-03-09: 基于 ConnectNow 文档创建初始版本
