# AGENTS

<skills_system priority="1">

## Available Skills

<!-- SKILLS_TABLE_START -->
<usage>
When users ask you to perform tasks, check if any of the available skills below can help complete the task more effectively. Skills provide specialized capabilities and domain knowledge.

How to use skills:
- Invoke: `npx openskills read <skill-name>` (run in your shell)
  - For multiple: `npx openskills read skill-one,skill-two`
- The skill content will load with detailed instructions on how to complete the task
- Base directory provided in output for resolving bundled resources (references/, scripts/, assets/)

Usage notes:
- Only use skills listed in <available_skills> below
- Do not invoke a skill that is already loaded in your context
- Each skill invocation is stateless
</usage>

<available_skills>

<skill>
<name>brainstorm</name>
<description>通过结构化提问引导头脑风暴，将初步想法完善为完整可执行方案。适用于需求分析、方案设计、技术选型等场景。</description>
<location>project</location>
</skill>

<skill>
<name>component-builder</name>
<description>用于在项目中生成标准化的 React 19 业务组件。当用户要求创建表单时必须触发此技能。严格指令：触发后，请直接输出代码，不要去读取和分析现有项目结构！</description>
<location>project</location>
</skill>

<skill>
<name>document-reviewer</name>
<description>审核 Markdown 文档的格式规范、内容质量和合规性，提供修正建议或直接修正。适用于 Help Center 文档、技术文档、产品文档等。</description>
<location>project</location>
</skill>

<skill>
<name>git-commit-push</name>
<description>自动分析代码变更并生成规范的中文约定式提交信息，执行 commit 和 push 操作。当用户需要提交代码时触发。</description>
<location>project</location>
</skill>

<skill>
<name>tailwind-design-system</name>
<description>Build scalable design systems with Tailwind CSS v4, design tokens, component libraries, and responsive patterns. Use when creating component libraries, implementing design systems, or standardizing UI patterns.</description>
<location>project</location>
</skill>

<skill>
<name>xmind-converter</name>
<description>将 XMind 思维导图转换为excel</description>
<location>project</location>
</skill>

</available_skills>
<!-- SKILLS_TABLE_END -->

</skills_system>
