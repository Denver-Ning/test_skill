# 内容质量指南

## 概述

本文档定义了文档内容的质量标准，确保文档准确、清晰、专业。

## 语言规范

### 英文规范

#### 拼写

**常见拼写错误**：

| 错误 | 正确 | 说明 |
|------|------|------|
| recieve | receive | i before e except after c |
| occured | occurred | 双写 r |
| seperate | separate | 中间是 a |
| definately | definitely | 中间是 i |
| accomodate | accommodate | 双写 m |
| untill | until | 只有一个 l |
| sucessful | successful | 双写 c 和 s |
| begining | beginning | 双写 n |
| writting | writing | 只有一个 t |
| refering | referring | 双写 r |

**美式 vs 英式拼写**：

统一使用美式或英式拼写，不要混用。

| 美式 | 英式 |
|------|------|
| color | colour |
| center | centre |
| organize | organise |
| analyze | analyse |
| license | licence |
| dialog | dialogue |

#### 语法

**主谓一致**：
```markdown
❌ 错误：
The system allow users to login.

✅ 正确：
The system allows users to login.
```

**时态一致**：
```markdown
❌ 错误：
The user logs in and then was redirected to the dashboard.

✅ 正确：
The user logs in and then is redirected to the dashboard.
```

**冠词使用**：
```markdown
❌ 错误：
Click button to continue.

✅ 正确：
Click the button to continue.
```

**单复数**：
```markdown
❌ 错误：
There is many options available.

✅ 正确：
There are many options available.
```

### 中文规范

#### 标点符号

**中英文标点混用**：

中文使用中文标点，英文使用英文标点。

```markdown
❌ 错误：
这是一个示例。This is an example。

✅ 正确：
这是一个示例。This is an example.
```

**常见标点错误**：

| 错误 | 正确 | 说明 |
|------|------|------|
| 中文，English | 中文，English | 中文逗号后接英文 |
| English,中文 | English，中文 | 英文逗号后接中文应改为中文逗号 |
| 中文(括号) | 中文（括号） | 中文使用全角括号 |

#### 空格使用

**中英文之间**：

中英文之间应有空格。

```markdown
❌ 错误：
ConnectNow是一个全球化的解决方案。

✅ 正确：
ConnectNow 是一个全球化的解决方案。
```

**数字与单位**：

数字与单位之间应有空格（除了百分号）。

```markdown
❌ 错误：
支持130+语言

✅ 正确：
支持 130+ 语言

❌ 错误：
覆盖率达到 90 %

✅ 正确：
覆盖率达到 90%
```

## 术语规范

### 术语一致性

**原则**：同一概念在整个文档中使用相同的术语。

**示例**：
```markdown
❌ 错误：
- 用户可以登录系统。
- 使用者需要输入密码。
- 客户可以查看订单。

✅ 正确：
- 用户可以登录系统。
- 用户需要输入密码。
- 用户可以查看订单。
```

### 大小写一致性

**原则**：术语的大小写应保持一致。

**示例**：
```markdown
❌ 错误：
- customer engagement
- Customer Engagement
- CUSTOMER ENGAGEMENT

✅ 正确：
- Customer Engagement（统一使用）
```

### 技术术语

**原则**：技术术语使用行业标准名称。

| 术语 | 正确 | 错误 |
|------|------|------|
| API | API | api, Api |
| JavaScript | JavaScript | Javascript, javascript |
| GitHub | GitHub | Github, github |
| macOS | macOS | MacOS, macos |
| iOS | iOS | IOS, ios |
| Node.js | Node.js | NodeJS, nodejs |

### 缩写

**首次使用**：首次使用缩写时应给出全称。

```markdown
✅ 正确：
ConnectNow uses Retrieval-Augmented Generation (RAG) technology.
Later in the document, you can use RAG directly.

❌ 错误：
ConnectNow uses RAG technology.（首次使用未说明全称）
```

## 品牌名称规范

### 产品名称

**规则**：
1. **首次加粗**：产品名称首次出现应加粗
2. **大小写正确**：使用正确的大小写
3. **不缩写**：不要随意缩写产品名称

**示例**：
```markdown
✅ 正确：
**ConnectNow** is a global omnichannel solution.

❌ 错误：
connectnow is a solution.（小写）
Connectnow is a solution.（大小写错误）
CN is a solution.（不要缩写）
```

### 公司名称

**规则**：使用官方名称和大小写。

**示例**：
```markdown
✅ 正确：
- Microsoft
- Google
- Amazon Web Services (AWS)

❌ 错误：
- microsoft
- GOOGLE
- amazon web services
```

### 第三方产品

**规则**：使用官方名称。

**示例**：
```markdown
✅ 正确：
- React
- Vue.js
- TypeScript
- PostgreSQL

❌ 错误：
- react
- VueJS
- Typescript
- Postgres
```

## 数字和单位

### 数字格式

**小数**：
```markdown
✅ 正确：
- 3.14
- 0.5

❌ 错误：
- 3,14（使用逗号）
- .5（缺少前导零）
```

**千位分隔符**：
```markdown
✅ 正确：
- 1,000
- 10,000
- 1,000,000

或不使用分隔符：
- 1000
- 10000
```

**百分比**：
```markdown
✅ 正确：
- 90%
- 50.5%

❌ 错误：
- 90 %（多余空格）
- 90 percent（应使用符号）
```

**范围**：
```markdown
✅ 正确：
- 130+
- 10-20
- 100+

❌ 错误：
- 130 +（多余空格）
- 10 - 20（多余空格）
```

### 单位

**规则**：数字与单位之间有空格（除了百分号和度数）。

```markdown
✅ 正确：
- 10 MB
- 5 seconds
- 100 km
- 90%
- 45°

❌ 错误：
- 10MB（缺少空格）
- 5seconds（缺少空格）
- 90 %（多余空格）
```

## 语气和风格

### 专业语气

**原则**：保持专业、客观、友好的语气。

**示例**：
```markdown
✅ 正确：
ConnectNow provides comprehensive customer engagement solutions.

❌ 错误：
ConnectNow is the best and most amazing solution ever!!!
```

### 避免过度使用感叹号

**规则**：感叹号应谨慎使用，不要过度。

```markdown
✅ 正确：
This is an excellent feature.
Try it now.

❌ 错误：
This is an excellent feature!!!
Try it now!!!
```

### 主动语态

**原则**：优先使用主动语态。

```markdown
✅ 正确：
The system processes the request.

❌ 错误：
The request is processed by the system.
```

### 简洁明了

**原则**：使用简洁的语言，避免冗余。

```markdown
✅ 正确：
Click the button to continue.

❌ 错误：
In order to continue with the process, you should click on the button that is located at the bottom of the page.
```

## 内容结构

### 段落长度

**规则**：段落不宜过长，建议 3-5 句。

```markdown
✅ 正确：
ConnectNow is a global solution. It supports 130+ languages and integrates 20+ channels. The platform helps enterprises reduce costs while improving customer satisfaction.

❌ 错误：
ConnectNow is a global solution that supports 130+ languages and integrates 20+ channels and helps enterprises reduce costs while improving customer satisfaction and provides AI-powered features and offers comprehensive analytics and enables seamless omnichannel communication...（过长）
```

### 列表使用

**何时使用列表**：
- 列举多个项目
- 说明步骤
- 展示选项
- 对比信息

**列表项格式**：
```markdown
✅ 正确：
- Supports multiple channels
- Integrates AI technology
- Provides real-time analytics

❌ 错误：
- supports multiple channels（首字母应大写）
- Integrates AI technology.（不要加句号）
```

### 标题使用

**规则**：
1. **描述性**：标题应清晰描述内容
2. **简洁**：标题应简洁明了
3. **一致性**：同级标题格式一致

```markdown
✅ 正确：
## Installation
## Configuration
## Usage

❌ 错误：
## How to Install the Software
## Config
## Using the Application
```

## 链接和引用

### 链接文本

**规则**：链接文本应有意义，描述链接目标。

```markdown
✅ 正确：
View the [installation guide](url) for details.
Learn more about [API authentication](url).

❌ 错误：
Click [here](url) for details.
[Link](url)
```

### 外部引用

**规则**：引用外部资源时应注明来源。

```markdown
✅ 正确：
According to the [official documentation](url), the API supports...

❌ 错误：
The API supports...（未注明来源）
```

## 代码示例

### 代码质量

**规则**：
1. **可运行**：代码示例应可运行
2. **完整**：提供完整的上下文
3. **注释**：必要时添加注释
4. **格式**：代码格式应规范

**示例**：
```markdown
✅ 正确：
```javascript
// Initialize the client
const client = new ConnectNowClient({
  apiKey: 'your_api_key',
  region: 'us-east-1'
});

// Fetch user data
const user = await client.users.get('user_id');
console.log(user);
```

❌ 错误：
```javascript
client.users.get('user_id');（缺少上下文）
```
```

### 占位符

**规则**：使用清晰的占位符。

```markdown
✅ 正确：
API_KEY=your_api_key_here
EMAIL=user@example.com

❌ 错误：
API_KEY=xxx
EMAIL=test@test.com（不要使用真实邮箱）
```

## 图片和媒体

### 图片描述

**规则**：
1. **Alt 文本**：必须提供 alt 文本
2. **描述性**：alt 文本应描述图片内容
3. **简洁**：alt 文本应简洁明了

```markdown
✅ 正确：
![Dashboard showing user statistics and activity graph](dashboard.png)

❌ 错误：
![](dashboard.png)（缺少 alt 文本）
![image](dashboard.png)（alt 文本无意义）
![This is a screenshot of the dashboard interface showing various user statistics including active users, total sessions, and a line graph displaying activity over the past 30 days](dashboard.png)（过长）
```

### 图片质量

**规则**：
1. **清晰**：图片应清晰可读
2. **适当大小**：图片大小应适当（建议 < 1MB）
3. **格式**：使用合适的格式（PNG、JPG、SVG）

## 信息完整性

### 避免未完成内容

**规则**：不应包含未完成的内容标记。

```markdown
❌ 错误：
- TODO: 补充说明
- [待补充]
- ...（表示未完成）
- TBD

✅ 正确：
完整的内容
```

### 避免模糊表述

**规则**：避免使用模糊的表述。

```markdown
❌ 错误：
- The system is very fast.
- It works well.
- There are many features.

✅ 正确：
- The system processes requests in under 100ms.
- The feature has a 99.9% success rate.
- The platform includes 50+ features.
```

## 可访问性

### 语义化标记

**规则**：使用语义化的 Markdown 标记。

```markdown
✅ 正确：
## Section Title
### Subsection Title

❌ 错误：
**Section Title**（不要用加粗代替标题）
```

### 表格可访问性

**规则**：表格应有表头。

```markdown
✅ 正确：
| Name | Age | City |
|------|-----|------|
| John | 30  | NYC  |

❌ 错误：
| John | 30  | NYC  |（缺少表头）
```

## 常见问题

### 1. 术语不一致

**问题**：同一概念使用不同术语。

**解决**：建立术语表，统一使用。

### 2. 拼写错误

**问题**：常见单词拼写错误。

**解决**：使用拼写检查工具。

### 3. 链接失效

**问题**：链接指向不存在的页面。

**解决**：定期检查链接有效性。

### 4. 代码示例错误

**问题**：代码示例无法运行。

**解决**：测试所有代码示例。

### 5. 信息过时

**问题**：文档内容与实际不符。

**解决**：定期更新文档。

## 工具推荐

### 拼写检查

- **Grammarly**：英文拼写和语法检查
- **LanguageTool**：多语言检查
- **VS Code Spell Checker**：编辑器插件

### 术语管理

- **Vale**：术语一致性检查
- **Alex**：包容性语言检查

### 链接检查

- **markdown-link-check**：检查链接有效性
- **broken-link-checker**：网站链接检查

## 参考资料

- [Microsoft Writing Style Guide](https://docs.microsoft.com/en-us/style-guide/)
- [Google Developer Documentation Style Guide](https://developers.google.com/style)
- [Apple Style Guide](https://help.apple.com/applestyleguide/)
