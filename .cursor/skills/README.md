# Skills 目录

本目录包含所有可用的 Agent Skills。

## 已实现的 Skills

### 1. git-commit-push（代码提交自动化）

**优先级**: P0（最高）

**功能**: 自动分析代码变更并生成规范的中文约定式提交信息，执行 commit 和 push 操作。

**使用方法**:
```bash
/git-commit-push
/git-commit-push --no-push
/git-commit-push --scope=用户模块
```

**文件结构**:
```
git-commit-push/
├── SKILL.md                              # 主要文档
└── references/
    └── commit-conventions.md             # 中文约定式提交规范
```

**核心特性**:
- 智能识别变更类型（feat/fix/docs等）
- 自动生成中文 commit message
- 支持约定式提交规范
- Push 前安全确认机制
- 敏感文件检测

---

### 2. document-reviewer（文档审查）

**优先级**: P1（第二）

**功能**: 审核 Markdown 文档的格式规范、内容质量和合规性，提供修正建议或直接修正。

**使用方法**:
```bash
/document-reviewer <file_path>
/document-reviewer <file_path> --fix
/document-reviewer <file_path> --type=helpcenter
```

**文件结构**:
```
document-reviewer/
├── SKILL.md                              # 主要文档
└── references/
    ├── format-rules.md                   # Markdown 格式规则
    ├── content-guidelines.md             # 内容质量指南
    └── helpcenter-standards.md           # Help Center 特定规范
```

**核心特性**:
- Markdown 格式检查
- 内容质量审查
- 术语一致性检查
- Help Center 文档标准
- 敏感信息检测
- 自动修正功能

**审查维度**:
- 格式规范（语法、标题层级、列表格式）
- 内容质量（拼写、术语、品牌名称）
- Help Center 规则（产品名称加粗、核心概念强调）
- 合规性（敏感信息、版权声明、可访问性）

---

### 3. brainstorm（头脑风暴）

**优先级**: P2（第三）

**功能**: 通过结构化提问引导头脑风暴，将初步想法完善为完整可执行方案。

**使用方法**:
```bash
/brainstorm "你的初步想法"
/brainstorm --template=feature
/brainstorm --template=problem
/brainstorm --template=technical
```

**文件结构**:
```
brainstorm/
├── SKILL.md                              # 主要文档
└── references/
    ├── question-templates.md             # 提问模板
    └── output-template.md                # 方案文档模板
```

**核心特性**:
- 结构化提问流程
- 多种模板支持（功能设计/问题解决/技术选型）
- 引导式对话
- 自动生成方案文档

**对话阶段**:
1. 问题定义（5-10分钟）
2. 方案探索（10-15分钟）
3. 细节完善（10-15分钟）
4. 方案输出（5分钟）

---

### 4. xmind-converter（XMind 转换）

**优先级**: P3（第四）

**功能**: 将 XMind 思维导图转换为标准 Excel 测试用例格式。

**使用方法**:
```bash
/xmind-converter <xmind_file_path>
/xmind-converter <xmind_file_path> --output=testcases.csv
/xmind-converter <xmind_file_path> --format=excel
```

**文件结构**:
```
xmind-converter/
├── SKILL.md                              # 主要文档
├── references/
│   ├── conversion-rules.md               # 转换规则说明
│   └── testcase-template.md             # 测试用例模板
└── scripts/
    └── xmind_parser.py                   # XMind 解析脚本
```

**核心特性**:
- XMind 文件解析
- 层级结构映射
- 智能识别步骤和预期结果
- 优先级自动识别
- 生成 CSV/Excel 文件

**层级映射**:
- 一级节点 → 模块
- 二级节点 → 功能点
- 三级节点 → 用例标题
- 四级节点 → 测试步骤/预期结果

---

## 现有 Skills

### component-builder（组件构建器）

用于在项目中生成标准化的 React 19 业务组件。

### tailwind-design-system（Tailwind 设计系统）

构建可扩展的 Tailwind CSS v4 设计系统。

---

## 使用指南

### 调用 Skill

在对话中使用 `/skill-name` 格式调用 skill：

```bash
/git-commit-push
/document-reviewer docs/README.md
/brainstorm "设计用户反馈系统"
/xmind-converter testcases.xmind
```

### 查看 Skill 文档

每个 skill 的 `SKILL.md` 文件包含详细的使用说明、示例和最佳实践。

### 参考文档

每个 skill 的 `references/` 目录包含详细的参考文档和模板。

---

## 开发指南

### 创建新 Skill

1. 在 `.agents/skills/` 目录下创建新文件夹
2. 创建 `SKILL.md` 文件（必需）
3. 创建 `references/` 目录（可选）
4. 创建 `scripts/` 目录（可选）

### SKILL.md 格式

```markdown
---
name: skill-name
description: Skill 描述
metadata:
  requires:
    bins: ["required-binary"]
  version: "1.0.0"
---

# Skill 名称

详细说明...
```

---

## 更新记录

- 2026-03-09: 新增 git-commit-push、document-reviewer、brainstorm、xmind-converter 四个 skills
- 现有: component-builder、tailwind-design-system

---

## 贡献

欢迎贡献新的 skills 或改进现有 skills。
