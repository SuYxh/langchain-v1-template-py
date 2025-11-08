# LangChain 1.0 模板

这是一个基于 LangChain V1 的模板项目，提供了构建 LLM 应用程序的基础框架和最佳实践。本模板展示了如何创建智能代理、集成工具和与大型语言模型交互，可作为开发 LLM 应用的起点。

## 功能特性

- 🤖 **智能代理框架**：基于 LangChain Agents 创建可扩展的智能代理
- 🔧 **工具集成**：演示如何创建和注册自定义工具
- 🧩 **模型兼容性**：支持 OpenAI 兼容接口的各种模型（示例中使用 Qwen3-8B）
- 🔑 **环境变量管理**：使用 python-dotenv 安全管理 API 密钥
- 📦 **现代 Python 项目结构**：使用 pyproject.toml 管理依赖和项目配置

## 技术栈

- **Python 3.10+**：基础编程语言
- **LangChain 1.0+**：LLM 应用开发框架
- **LangGraph**：构建状态管理和多步骤工作流
- **Pydantic 2.0+**：数据验证和设置管理
- **OpenAI 兼容接口**：与各种 LLM 模型交互

## 项目结构

```
langchain-v1-template/
├── main.py              # 主程序入口
├── pyproject.toml       # 项目配置和依赖管理
├── .env.example         # 环境变量示例（需自行创建）
├── .python-version      # Python 版本指定
├── .gitignore           # Git 忽略文件配置
└── README.md            # 项目文档
```

## 快速开始

### 1. 环境要求

- Python 3.10 或更高版本
- 访问 SiliconFlow API 或其他 OpenAI 兼容 API 的密钥
- [uv](https://github.com/astral-sh/uv) 包管理器（推荐，项目使用 uv.lock）

### 2. 安装依赖

```bash
# 克隆项目（如果适用）
git clone <repository-url>
cd langchain-v1-template

# 使用 uv 安装依赖
uv sync
```

### 3. 配置环境变量

创建一个 `.env` 文件，并添加您的 API 密钥：

```bash
# .env
SILICONFLOW_API_KEY=your_api_key_here
```

### 4. 运行项目

```bash
python main.py
```

## 详细使用指南

### 智能代理创建

本模板展示了如何使用 `create_agent` 创建智能代理，并为其配置工具和模型：

```python
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain.tools import tool

# 定义工具
@tool
def search(query: str) -> str:
    """Search for information."""
    return f"Results for: {query}"

# 初始化模型
model = ChatOpenAI(
    model="Qwen/Qwen3-8B",
    temperature=0.1,
    api_key=api_key,
    base_url="https://api.siliconflow.cn/v1",
)

# 创建代理
agent = create_agent(model, tools=[search])

# 使用代理
result = agent.invoke({
    "messages": [{"role": "user", "content": "你的查询内容"}],
})
```

### 添加自定义工具

您可以轻松添加自定义工具来扩展代理的能力：

```python
@tool
def your_custom_tool(param1: str, param2: int = 0) -> str:
    """工具描述：这将显示给 LLM 以决定是否使用该工具。"""
    # 实现工具逻辑
    return f"处理结果: {param1}, {param2}"

# 将新工具添加到工具列表
tools = [search, get_weather, your_custom_tool]
```

### 切换语言模型

要使用不同的语言模型，只需修改 `ChatOpenAI` 的配置：

```python
# 使用 OpenAI 官方 API
model = ChatOpenAI(
    model="gpt-4",
    temperature=0.7,
    api_key="your_openai_api_key",
    base_url="https://api.openai.com/v1",
)

# 或使用其他兼容模型
model = ChatOpenAI(
    model="other-model-name",
    temperature=0.5,
    api_key="your_api_key",
    base_url="https://your-api-endpoint.com/v1",
)
```

## 高级配置

### LangSmith 追踪

要启用 LangSmith 进行调试和监控，请在环境变量中添加：

```bash
LANGSMITH_API_KEY=your_langsmith_api_key
LANGSMITH_TRACING=true
```

### 代理参数调优

根据您的需求调整代理参数：

- **temperature**：控制输出的随机性（0-1，越低越确定）
- **max_tokens**：限制生成的最大令牌数
- **timeout**：设置 API 请求超时时间

## 扩展指南

### 添加更多工具

1. 在 `main.py` 中使用 `@tool` 装饰器创建新工具
2. 将新工具添加到工具列表中
3. 重新运行应用程序以使用更新后的代理

### 构建复杂工作流

对于更复杂的应用程序，考虑使用 LangGraph 构建有状态的多步骤工作流：

```python
from langgraph.graph import Graph

# 定义工作流节点和边
workflow = Graph()
# ... 添加节点和边 ...

# 编译并运行工作流
app = workflow.compile()
result = app.invoke({
    "messages": [{"role": "user", "content": "你的查询内容"}],
})
```

## 开发最佳实践

1. **模块化设计**：将功能拆分为独立的模块
2. **类型提示**：使用 Python 类型提示增强代码可读性
3. **异常处理**：实现适当的错误处理和重试逻辑
4. **日志记录**：添加详细的日志以便调试和监控
5. **测试**：为关键功能编写单元测试
6. **代码格式化**：使用 Black 保持一致的代码风格

### 代码格式化

项目使用 Black 进行代码格式化，确保代码风格的一致性：

```bash
# 使用 uv 运行 Black
uv run black .

# 或直接使用 Black
black .
```

## 故障排除

### 常见问题

1. **API 密钥错误**：确保 `.env` 文件中的 API 密钥正确，且文件位于项目根目录
2. **依赖冲突**：使用虚拟环境并确保依赖版本兼容
3. **超时问题**：增加 `timeout` 参数或检查网络连接

### 调试技巧

- 启用 LangSmith 追踪以查看详细的执行流程
- 添加打印语句以检查中间结果
- 验证工具定义和描述是否清晰

## 许可证

[MIT License](https://opensource.org/licenses/MIT)

## 贡献

欢迎提交 Issues 和 Pull Requests 来改进这个模板项目！

## 致谢

- [LangChain](https://www.langchain.com/) 团队提供的优秀框架
- [SiliconFlow](https://siliconflow.cn/) 提供的模型访问服务