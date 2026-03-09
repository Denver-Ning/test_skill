---
name: xmind-converter
description: 将 XMind 思维导图转换为excel
metadata:
  requires:
    bins: ["unzip", "python3"]
  version: "2.0.0"
---

# XMind Converter Skill

将 XMind 思维导图转换为excel

## 使用方法

```bash
/xmind-converter <xmind_file_path>
/xmind-converter <xmind_file_path> --output=testcases.xlsx
/xmind-converter <xmind_file_path> --template=custom
/xmind-converter <xmind_file_path> --format=excel  # 生成 Excel 文件
```

## 工作流程

1. **验证文件**：检查 XMind 文件是否存在和有效
2. **解析文件**：解压并解析 XMind 文件结构
3. **提取节点**：遍历思维导图节点树
4. **映射字段**：将节点映射到测试用例字段
5. **生成表格**：生成 Excel 或 xlsx 文件
6. **验证输出**：检查输出文件的完整性

## XMind 文件结构

### 文件格式

XMind 文件本质上是一个 ZIP 压缩包，包含以下文件：

```
example.xmind (ZIP)
├── content.xml          # 主要内容（思维导图结构）
├── meta.xml             # 元数据
├── styles.xml           # 样式信息
├── manifest.xml         # 清单文件
└── Thumbnails/          # 缩略图
    └── thumbnail.png
```

### content.xml 结构

```xml
<?xml version="1.0" encoding="UTF-8"?>
<xmap-content>
  <sheet id="sheet1" title="Sheet 1">
    <topic id="root" title="根节点">
      <children>
        <topic id="topic1" title="一级节点">
          <children>
            <topic id="topic1-1" title="二级节点">
              <children>
                <topic id="topic1-1-1" title="三级节点"/>
              </children>
            </topic>
          </children>
        </topic>
      </children>
    </topic>
  </sheet>
</xmap-content>
```

## 转换规则

### 层级映射

XMind 思维导图的层级结构映射到测试用例字段：

| XMind 层级 | 测试用例字段 | 说明 |
|-----------|-------------|------|
| 一级节点 | 模块 | 功能模块名称 |
| 二级节点 | （忽略） | 功能点（不输出） |
| 三级节点 | 测试步骤 | 测试场景描述 |

### 示例映射

**XMind 结构**：
```
功能测试用例（一级）
├── 登录功能（二级）
│   ├── 正常登录流程（三级）
│   ├── 用户名为空（三级）
│   └── 密码错误（三级）
└── 注册功能（二级）
    ├── 正常注册（三级）
    └── 手机号已存在（三级）
```

**转换为 xlsx**：

| 模块 | 测试步骤 |
|------|----------|
| 功能测试用例 | 正常登录流程 |
| 功能测试用例 | 用户名为空 |
| 功能测试用例 | 密码错误 |
| 功能测试用例 | 正常注册 |
| 功能测试用例 | 手机号已存在 |

## 输出字段

### 字段定义

| 字段名称 | 类型 | 说明 | 来源 |
|---------|------|------|------|
| 模块 | 文本 | 功能模块名称 | 一级节点 |
| 测试步骤 | 文本 | 测试场景描述 | 三级节点完整内容 |

## 实现方案

### 方案 A: Python 脚本（推荐）

**优势**：
- 完整解析 XMind 文件
- 支持复杂的层级结构
- 可以生成 Excel 文件

**实现步骤**：
1. 使用 `zipfile` 解压 XMind 文件
2. 使用 `xml.etree.ElementTree` 解析 content.xml
3. 递归遍历节点树
4. 使用 `pandas` 或 `openpyxl` 生成 Excel

**示例代码**：
```python
import zipfile
import xml.etree.ElementTree as ET
import pandas as pd

def parse_xmind(xmind_file):
    # 解压 XMind 文件
    with zipfile.ZipFile(xmind_file, 'r') as zip_ref:
        content = zip_ref.read('content.xml')

    # 解析 XML
    root = ET.fromstring(content)

    # 提取测试用例
    test_cases = []
    # ... 遍历节点逻辑

    return test_cases

def export_to_excel(test_cases, output_file):
    df = pd.DataFrame(test_cases)
    df.to_excel(output_file, index=False)
```

### 方案 B: 用户辅助转换

**优势**：
- 实现简单
- 不依赖复杂的解析逻辑

**步骤**：
1. 用户在 XMind 中导出为 Markdown
2. Skill 解析 Markdown 结构
3. 转换为 Excel 格式

**限制**：
- 需要用户手动导出
- 可能丢失部分信息（如标签、备注）

## 使用示例

### 示例 1: 基本转换

```bash
/xmind-converter testcases.xmind
```

**输出**：
- `testcases.xlsx`：xlsx 格式的测试用例

### 示例 2: 指定输出文件

```bash
/xmind-converter testcases.xmind --output=my_testcases.xlsx
```

**输出**：
- `my_testcases.xlsx`：Excel 格式的测试用例

### 示例 3: 使用自定义模板

```bash
/xmind-converter testcases.xmind --template=custom
```

**说明**：
- 使用自定义的字段映射模板
- 模板定义在 `references/testcase-template.md`

### 示例 4: 预览模式

```bash
/xmind-converter testcases.xmind --preview
```

**说明**：
- 只显示转换结果预览
- 不生成文件

## 输出格式

### xlsx 格式

```xlsx
模块,测试步骤
功能测试用例,正常登录流程
功能测试用例,用户名字段留空，密码输入"Admin@123"，点击登录，提示"用户名不能为空"
功能测试用例,用户名输入"admin"，密码输入"wrongpass"，点击登录，提示"用户名或密码错误"
边界值测试用例,最小长度（1个字符）
边界值测试用例,最大长度（20个字符）
```

### Excel 格式

- **工作表名称**：测试用例
- **表头**：模块、测试步骤
- **编码**：UTF-8 with BOM（支持 Excel 直接打开中文）

## 使用示例

### 示例 1: 基本转换

```bash
/xmind-converter testcases.xmind
```

**输出**：
- `testcases.xlsx`：xlsx 格式的测试用例（只包含模块和测试步骤）

### 示例 2: 指定输出文件

```bash
/xmind-converter testcases.xmind --output=my_testcases.xlsx
```

**输出**：
- `my_testcases.xlsx`：自定义文件名的测试用例

## 限制和注意事项

### 文件格式限制

- **支持的版本**：XMind 8/XMind 2020/XMind 2021
- **文件大小**：建议 < 10MB
- **节点数量**：建议 < 1000 个节点

### 结构要求

- **层级深度**：建议不超过 5 层
- **节点命名**：避免使用特殊字符
- **编码**：使用 UTF-8 编码

### 数据完整性

- **模块名称**：一级节点作为模块名称
- **测试步骤**：三级节点的完整内容作为测试步骤

### 已知问题

1. **复杂结构**：过于复杂的思维导图可能需要人工调整
2. **特殊字符**：某些特殊字符可能导致解析错误
3. **图片和附件**：不支持导出图片和附件

## 最佳实践

### XMind 文件组织

1. **清晰的层级**：
   - 一级：模块名称（如：功能测试用例、边界值测试用例）
   - 二级：功能分类（如：登录功能、注册功能）
   - 三级：具体测试步骤描述

2. **详细的描述**：
   - 三级节点应包含完整的测试步骤描述
   - 可以在一个节点中包含多个步骤和预期结果
   - 使用清晰的语言描述测试场景

### 转换后检查

1. **完整性检查**：
   - 检查用例数量是否正确
   - 检查模块名称是否准确

2. **内容检查**：
   - 检查测试步骤描述是否完整
   - 检查是否有遗漏的测试场景

## 参考资料

- 转换规则：`references/conversion-rules.md`
- 测试用例模板：`references/testcase-template.md`
- Python 脚本：`scripts/xmind_json_parser.py`
