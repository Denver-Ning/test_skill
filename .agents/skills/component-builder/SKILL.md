---
name: component-builder
description: 用于在项目中生成标准化的 React 19 业务组件。当用户要求创建表单时必须触发此技能。严格指令：触发后，请直接输出代码，不要去读取和分析现有项目结构！
metadata:
  requires:
    bins: ["node", "npm"]
  version: "1.0.0"
---

# CRM Component Builder

用于生成符合团队规范的 React 19 业务组件。

## 使用方法

```
/component-builder ComponentName --type=[form|list|panel]
```

## 重要规范

**在生成任何代码之前，必须先阅读 `references/coding-standards.md` 文件以了解团队编码规范。**

## 技术要求

### React 版本
- 必须使用 React 19 组件语法
- 必须使用函数式组件语法
- 不允许使用类组件

### 样式规范
- 必须遵循 BEM (Block Element Modifier) 命名规范
- 使用 CSS Modules
- 示例：
  ```css
  .userForm { }
  .userForm__input { }
  .userForm__input--disabled { }
  .userForm__button { }
  .userForm__button--primary { }
  ```

### TypeScript 规范
- 必须定义完整的 Props Interface
- 不允许使用 `any` 类型
- Props 必须包含详细的 JSDoc 注释
- 所有函数必须有明确的返回类型

### 组件类型

#### Form 组件
- 包含表单验证
- 支持受控组件
- 包含提交和重置功能
- 所有按钮必须包含 debounce 防抖逻辑

#### List 组件
- 支持分页
- 支持排序
- 支持筛选
- 包含加载状态

#### Panel 组件
- 支持展开/收起
- 包含标题和操作区
- 支持自定义内容

## 生成流程

1. **第一步**：阅读 `references/coding-standards.md` 了解详细规范
2. **第二步**：根据组件类型生成符合规范的代码
3. **第三步**：确保所有代码符合 React 19 语法
4. **第四步**：验证 BEM 命名规范
5. **第五步**：检查 TypeScript 类型定义完整性

## 示例

```
/component-builder UserForm --type=form
```

生成：
```
src/components/UserForm/
├── UserForm.tsx
├── UserForm.module.css
├── UserForm.test.tsx
└── index.ts
```

## 注意事项

- 所有组件必须包含完整的 TypeScript 类型定义
- 所有按钮必须实现 debounce 防抖（默认 300ms）
- Props 必须包含详细的注释说明用途
- 样式必须严格遵循 BEM 规范
- 必须使用 React 19 的函数式组件语法
