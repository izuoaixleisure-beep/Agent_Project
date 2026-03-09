# 扫地机器人 ReAct Agent 智能客服系统

基于 LangChain + LangGraph 的智能客服系统，面向扫地机器人业务场景，支持 RAG 检索、多工具调用与个性化使用报告生成。

## 项目简介

系统采用 ReAct Agent 架构，能够根据用户问题自动决策调用多种工具：
- **RAG 知识检索**：基于向量库回答产品使用、保养等专业问题
- **环境信息获取**：结合用户所在城市、天气提供针对性建议
- **个人报告生成**：按用户 ID 和月份生成使用数据分析报告

通过 Streamlit 提供对话式交互界面，支持流式输出与会话历史。

## 技术栈

- **框架**：Python, LangChain, LangGraph, Streamlit
- **模型**：通义千问 ChatTongyi (qwen3-max), DashScope Embeddings
- **向量库**：Chroma
- **部署**：Docker, Docker Compose

## 快速开始

### 环境准备

需要准备 DashScope API Key（通义千问）：
```bash
# Windows PowerShell
$env:DASHSCOPE_API_KEY="sk-your-api-key"

# Linux/Mac
export DASHSCOPE_API_KEY="sk-your-api-key"
```

### 方式一：本地运行

```bash
# 安装依赖
pip install -r requirements.txt

# 启动 Streamlit
streamlit run app.py
```

访问 http://localhost:8501

### 方式二：Docker 部署

```bash
# 构建并启动
docker-compose up -d --build

# 查看日志
docker-compose logs -f
```

访问 http://localhost:8501

**注意**：国内用户如需代理访问 DashScope，启动前设置：
```bash
$env:HTTP_PROXY="http://127.0.0.1:7890"
$env:HTTPS_PROXY="http://127.0.0.1:7890"
docker-compose up -d
```

## 项目结构

```
Agent_Project/
├── agent/              # ReAct Agent 核心
│   ├── react_agent.py  # Agent 主类
│   └── tool/           # 工具与中间件
│       ├── agent_tools.py      # 业务工具
│       └── middleware.py       # 监控、日志、提示词切换
├── rag/                # RAG 检索服务
│   ├── vector_store.py # Chroma 向量库操作
│   └── rag_service.py  # RAG 总结服务
├── utils/              # 工具模块
│   ├── config_handler.py   # YAML 配置加载
│   ├── path_tool.py        # 路径处理
│   ├── logger_handler.py   # 日志
│   └── prompt_loader.py    # 提示词加载
├── model/              # 模型工厂
│   └── factory.py      # Chat/Embedding 模型封装
├── config/             # 配置文件
│   ├── chroma.yml      # 向量库配置
│   ├── rag.yml         # RAG 配置
│   ├── agent.yml       # Agent 配置
│   └── prompts.yml     # 提示词路径配置
├── prompts/            # 提示词文件
│   ├── main_prompt.txt         # 系统提示词
│   ├── rag_summarize.txt       # RAG 提示词
│   └── report_prompt.txt       # 报告生成提示词
├── data/               # 数据文件
│   └── external/
│       └── records.csv         # 模拟使用记录
├── app.py              # Streamlit 入口
├── requirements.txt    # Python 依赖
├── Dockerfile          # Docker 镜像构建
└── docker-compose.yml  # Docker Compose 配置
```

## 配置说明

### 向量库配置 (config/chroma.yml)

```yaml
persist_directory: chroma_db    # 向量库存储路径
chunk_size: 200                 # 文档分片大小
chunk_overlap: 20               # 分片重叠
allow_knowledge_file_type: ['.txt', '.pdf']  # 支持文件类型
```

### 模型配置 (config/rag.yml)

```yaml
chat_model_name: qwen3-max              # 对话模型
embedding_model_name: text-embedding-v4 # 嵌入模型
```

## 核心功能

### 1. 知识库问答

上传 PDF/TXT 文档到 `data/` 目录，系统会自动：
- 计算 MD5 去重
- 分片并写入 Chroma 向量库
- 基于检索结果生成专业回答

### 2. 多工具 ReAct 决策

Agent 根据系统提示词自动决策工具调用链：
- 普通问题：RAG 检索 → 生成回答
- 环境相关问题：获取位置 → 查询天气 → RAG 检索 → 综合回答
- 报告请求：标记场景 → 获取用户/月份 → 查询记录 → 生成报告

### 3. 中间件监控

- `monitor_tool`：记录工具调用日志
- `log_before_model`：模型调用前记录上下文
- `report_prompt_switch`：按场景动态切换提示词

## 注意事项

1. **API Key**：必须设置 `DASHSCOPE_API_KEY` 环境变量
2. **网络**：国内访问 DashScope 可能需要代理
3. **数据持久化**：`chroma_db/`、`logs/` 通过 Docker volume 挂载，不会丢失
4. **MD5 去重**：已处理的文件会记录在 `md5.text`，避免重复入库

## License

MIT
