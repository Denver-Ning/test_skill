---
name: git-commit-push
description: 自动分析代码变更并生成规范的中文约定式提交信息，执行 commit 和 push 操作。当用户需要提交代码时触发。
metadata:
  requires:
    bins: ["git"]
  version: "1.0.0"
---

# Git Commit & Push Skill

自动化代码提交流程，生成符合约定式提交规范的中文 commit message。

## 使用方法

```bash
/git-commit-push
/git-commit-push --no-push  # 只 commit 不 push
/git-commit-push --scope=用户模块  # 指定 scope
/git-commit-push --type=feat  # 指定 type
```

## 工作流程

1. **检查 git 状态**：获取未提交的文件和变更
2. **分析代码变更**：通过 `git diff` 分析变更内容
3. **识别变更类型**：根据文件类型和变更内容判断 type
4. **确定影响范围**：识别变更影响的模块或功能区域
5. **生成 commit message**：遵循中文约定式提交规范
6. **显示并确认**：展示生成的 commit message 供用户确认
7. **执行 commit**：提交代码到本地仓库
8. **询问 push**：询问用户是否推送到远程仓库（安全机制）

## Commit Message 规范

### 格式

```
<type>(<scope>): <subject>

[可选的 body]

[可选的 footer]
```

### Type 类型（中英文对照）

| Type | 中文 | 说明 | 示例 |
|------|------|------|------|
| **feat** | 新功能 | 新增功能或特性 | feat(用户模块): 添加登录功能 |
| **fix** | 修复 | 修复 bug | fix(订单): 修复支付金额计算错误 |
| **docs** | 文档 | 文档变更 | docs(README): 更新安装说明 |
| **style** | 格式 | 代码格式调整（不影响功能） | style(组件): 统一代码缩进格式 |
| **refactor** | 重构 | 代码重构（既不是新功能也不是修复） | refactor(数据库): 优化查询性能 |
| **perf** | 性能 | 性能优化 | perf(列表): 优化大数据渲染性能 |
| **test** | 测试 | 测试相关 | test(用户): 添加登录单元测试 |
| **build** | 构建 | 构建系统或外部依赖变更 | build(deps): 升级 React 到 19.0 |
| **ci** | CI | CI 配置文件和脚本变更 | ci(github): 添加自动部署流程 |
| **chore** | 杂项 | 其他不修改源代码的变更 | chore(config): 更新 ESLint 配置 |
| **revert** | 回滚 | 回滚之前的提交 | revert: 回滚 feat(用户模块): 添加登录功能 |

### Scope 范围

- **模块名称**：如"用户模块"、"订单系统"、"支付接口"
- **功能区域**：如"登录"、"注册"、"搜索"
- **组件名称**：如"Button"、"Form"、"Table"
- **文件类型**：如"配置"、"样式"、"测试"
- **多模块影响**：使用 "*" 或省略 scope

### Subject 主题

- **长度限制**：建议 50 字符以内
- **语言**：使用中文
- **动词开头**：如"添加"、"修复"、"更新"、"删除"、"优化"
- **不加句号**：结尾不使用句号或其他标点
- **描述清晰**：简洁明了地说明变更内容

### 示例

```
feat(用户模块): 添加登录功能
fix(订单): 修复支付金额计算错误
docs(README): 更新安装说明
style(组件): 统一代码缩进格式
refactor(数据库): 优化查询性能
perf(列表): 优化大数据渲染性能
test(用户): 添加登录单元测试
build(deps): 升级 React 到 19.0
chore(config): 更新 ESLint 配置
```

### 带 Body 的示例

```
feat(支付): 添加微信支付功能

- 集成微信支付 SDK
- 添加支付回调处理
- 实现订单状态同步

Closes #123
```

## 智能分析规则

### 文件类型识别

| 文件模式 | Type | 说明 |
|---------|------|------|
| 新增文件 | feat | 新增功能文件 |
| `*.md`, `*.txt`, `docs/**` | docs | 文档文件 |
| `*test.*`, `*spec.*`, `__tests__/**` | test | 测试文件 |
| `package.json`, `*.config.*`, `.gitignore` | chore/build | 配置文件 |
| `*.css`, `*.scss`, `*.less` | style | 样式文件（如果只是格式调整） |
| `.github/**`, `*.yml` (CI相关) | ci | CI 配置 |

### 变更内容识别

- **关键词检测**：
  - "fix", "修复", "bug" → fix
  - "add", "新增", "添加" → feat
  - "update", "更新", "优化" → refactor/perf
  - "remove", "删除", "移除" → refactor
  - "test", "测试" → test

- **Commit 信息检测**：
  - 检查 git log 中是否有相关的 issue 引用
  - 分析文件路径判断影响范围

### Scope 自动识别

- **目录结构**：根据文件路径识别模块
  - `src/components/User/**` → scope: 用户模块
  - `src/pages/Order/**` → scope: 订单
  - `src/api/payment/**` → scope: 支付接口

- **文件名称**：根据文件名识别功能
  - `LoginForm.tsx` → scope: 登录
  - `PaymentService.ts` → scope: 支付

## 安全机制

### Push 前确认

- **默认行为**：Push 前必须用户确认
- **显示信息**：
  - 将要推送的分支
  - 远程仓库地址
  - 提交数量
- **跳过确认**：使用 `--force-push` 参数（不推荐）

### 敏感文件检测

自动检测以下敏感文件，如果包含在变更中会发出警告：

- `.env`, `.env.*`
- `*secret*`, `*password*`, `*credential*`
- `*.key`, `*.pem`, `*.p12`
- `config/production.*`

### 大文件检测

- 检测超过 10MB 的文件
- 提示用户考虑使用 Git LFS

## 使用示例

### 示例 1：基本使用

```bash
# 用户修改了 src/components/UserForm.tsx
/git-commit-push

# AI 分析后生成：
# feat(用户模块): 添加用户表单验证功能
#
# - 添加邮箱格式验证
# - 添加密码强度检查
# - 优化错误提示信息

# 用户确认后执行 commit
# 询问是否 push
```

### 示例 2：只 commit 不 push

```bash
/git-commit-push --no-push

# 只执行 commit，不询问 push
```

### 示例 3：指定 scope

```bash
/git-commit-push --scope=支付模块

# 强制使用指定的 scope
```

### 示例 4：指定 type

```bash
/git-commit-push --type=fix

# 强制使用 fix 类型
```

## 错误处理

### 常见错误

1. **不在 git 仓库中**
   - 提示：当前目录不是 git 仓库
   - 建议：使用 `git init` 初始化仓库

2. **没有变更**
   - 提示：没有需要提交的变更
   - 建议：使用 `git status` 查看状态

3. **有未跟踪的重要文件**
   - 提示：发现未跟踪的重要文件
   - 建议：使用 `git add` 添加文件

4. **Merge 冲突**
   - 提示：存在未解决的合并冲突
   - 建议：先解决冲突再提交

5. **Push 失败**
   - 提示：推送失败（可能需要先 pull）
   - 建议：使用 `git pull --rebase` 同步远程变更

## 注意事项

1. **确保在 git 仓库中使用**
2. **建议先 review 代码变更**：使用 `git diff` 查看变更
3. **Push 操作会影响远程仓库**：请谨慎确认
4. **如果 commit message 不满意**：可以使用 `git commit --amend` 修改
5. **多人协作时**：push 前先 pull 最新代码
6. **保护分支**：某些分支可能有保护规则，push 可能失败

## 高级用法

### 自定义 Commit Message 模板

可以在项目根目录创建 `.gitmessage` 文件作为模板：

```
<type>(<scope>): <subject>

# 详细说明变更内容
# -
# -

# 关联的 Issue
# Closes #
```

### 配合 Git Hooks

建议配置 `commit-msg` hook 验证 commit message 格式：

```bash
#!/bin/sh
# .git/hooks/commit-msg

commit_msg=$(cat "$1")
pattern="^(feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert)(\(.+\))?: .{1,50}"

if ! echo "$commit_msg" | grep -qE "$pattern"; then
  echo "错误：Commit message 格式不符合规范"
  echo "格式：<type>(<scope>): <subject>"
  exit 1
fi
```

## 参考资料

- [约定式提交规范](https://www.conventionalcommits.org/zh-hans/)
- [Git 提交信息指南](https://github.com/RomuloOliveira/commit-messages-guide/blob/master/README_zh-CN.md)
- 详细规范：`references/commit-conventions.md`
