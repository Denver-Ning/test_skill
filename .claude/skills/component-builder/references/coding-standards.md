# CRM 团队编码规范

## TypeScript 类型规范

### 禁止使用 any 类型
```typescript
// ❌ 错误
const handleClick = (data: any) => { }

// ✅ 正确
interface ClickData {
  id: number;
  name: string;
}
const handleClick = (data: ClickData) => { }
```

### Props 必须定义完整的 Interface
```typescript
// ❌ 错误
export const UserCard = (props) => { }

// ✅ 正确
interface UserCardProps {
  /** 用户唯一标识符 */
  id: number;
  /** 用户姓名 */
  name: string;
  /** 用户邮箱地址 */
  email: string;
  /** 点击事件回调函数 */
  onClick?: (id: number) => void;
}

export const UserCard: React.FC<UserCardProps> = (props) => { }
```

## Props 注释规范

### 所有 Props 必须包含 JSDoc 注释
```typescript
interface FormProps {
  /** 表单标题，显示在表单顶部 */
  title: string;

  /** 表单初始值对象 */
  initialValues?: Record<string, unknown>;

  /** 表单提交回调函数，返回 Promise 表示异步提交 */
  onSubmit: (values: Record<string, unknown>) => Promise<void>;

  /** 是否显示重置按钮，默认为 true */
  showReset?: boolean;
}
```

## 按钮防抖规范

### 所有按钮必须实现 debounce 防抖
```typescript
import { useState, useCallback } from 'react';

// 防抖 Hook
const useDebounce = (callback: Function, delay: number = 300) => {
  const [timeoutId, setTimeoutId] = useState<NodeJS.Timeout | null>(null);

  return useCallback((...args: any[]) => {
    if (timeoutId) {
      clearTimeout(timeoutId);
    }

    const newTimeoutId = setTimeout(() => {
      callback(...args);
    }, delay);

    setTimeoutId(newTimeoutId);
  }, [callback, delay, timeoutId]);
};

// 使用示例
export const MyForm: React.FC = () => {
  const handleSubmit = useDebounce(() => {
    // 提交逻辑
  }, 300);

  return (
    <button onClick={handleSubmit}>提交</button>
  );
};
```

### 默认防抖延迟
- 普通按钮：300ms
- 搜索输入：500ms
- 表单提交：300ms

## React 19 规范

### 必须使用函数式组件
```typescript
// ❌ 错误 - 不允许使用类组件
class UserCard extends React.Component { }

// ✅ 正确 - 使用函数式组件
export const UserCard: React.FC<UserCardProps> = (props) => { }
```

### Hooks 使用规范
```typescript
// ✅ 正确的 Hooks 使用
import { useState, useEffect, useCallback } from 'react';

export const DataList: React.FC = () => {
  const [data, setData] = useState<Item[]>([]);

  const fetchData = useCallback(async () => {
    // 获取数据逻辑
  }, []);

  useEffect(() => {
    fetchData();
  }, [fetchData]);

  return <div>{/* 渲染逻辑 */}</div>;
};
```

## BEM 命名规范

### CSS Modules 必须遵循 BEM
```css
/* Block */
.userForm { }

/* Element */
.userForm__input { }
.userForm__button { }
.userForm__label { }

/* Modifier */
.userForm__input--disabled { }
.userForm__button--primary { }
.userForm__button--secondary { }
```

### 使用示例
```typescript
import styles from './UserForm.module.css';

export const UserForm: React.FC = () => {
  return (
    <form className={styles.userForm}>
      <label className={styles.userForm__label}>
        <input className={styles.userForm__input} />
      </label>
      <button className={`${styles.userForm__button} ${styles['userForm__button--primary']}`}>
        提交
      </button>
    </form>
  );
};
```

## 文件组织规范

### 组件目录结构
```
ComponentName/
├── ComponentName.tsx          # 组件主文件
├── ComponentName.module.css   # 样式文件
├── ComponentName.test.tsx     # 测试文件
└── index.ts                   # 导出文件
```

### 导出规范
```typescript
// index.ts
export { ComponentName } from './ComponentName';
export type { ComponentNameProps } from './ComponentName';
```

## 总结

1. **禁止使用 any 类型**，必须定义完整的 TypeScript Interface
2. **所有 Props 必须包含详细的 JSDoc 注释**说明用途
3. **所有按钮默认带有 debounce 防抖逻辑**（300ms）
4. **必须使用 React 19 函数式组件语法**
5. **样式必须遵循 BEM 命名规范**
