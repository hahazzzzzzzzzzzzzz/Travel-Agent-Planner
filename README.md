# Multi-Agent Travel Planner MVP

基于多智能体协作架构的个性化旅行/出差规划助手。

## 🌟 项目亮点
- **多 Agent 协作**：通过需求分析、信息检索、路径规划、方案审核四个角色分工，提升生成质量。
- **长链推理**：逻辑流覆盖了从模糊需求到结构化执行方案的全过程。
- **解耦设计**：各 Agent 独立，方便接入不同的 API 或本地模型。

## 📁 目录说明
- `main.py`: 核心代码逻辑。
- `.env.example`: 环境变量模板。
- `requirements.txt`: 依赖包。

## 🚀 快速开始
1. 安装依赖: `pip install -r requirements.txt`
2. 配置 `.env`: 将 `.env.example` 重命名为 `.env` 并填写 API Key。
3. 运行: `python main.py`

## 🛠️ 技术栈
- Python 3.8+
- OpenAI API (Compatible)
- python-dotenv
