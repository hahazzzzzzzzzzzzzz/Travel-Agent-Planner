import os
import json
from openai import OpenAI
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 初始化大模型客户端 (可替换为国内 API，如 智谱、Kimi、通义千问等)
client = OpenAI(
    api_key=os.getenv("API_KEY"),
    base_url=os.getenv("BASE_URL", "https://api.openai.com/v1")
)
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-3.5-turbo")

def call_llm(system_prompt, user_content):
    """通用的 LLM 调用函数"""
    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content}
            ],
            temperature=0.7
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"API 调用出错: {str(e)}"

# ==========================================
# Agent 1: 需求分析 Agent
# ==========================================
def requirement_agent(user_input):
    print("🤖 [Agent 1] 需求分析中...")
    system_prompt = """
    你是一个专业的旅行需求分析师。请从用户的自然语言中提取以下信息，并以 JSON 格式输出：
    {"destination": "目的地", "days": "天数", "budget": "预算", "preferences": "特殊偏好"}
    只输出 JSON 字符串，不含 Markdown 代码块。
    """
    result = call_llm(system_prompt, user_input)
    # 处理可能的 Markdown 包裹
    clean_result = result.replace('```json', '').replace('```', '').strip()
    return json.loads(clean_result)

# ==========================================
# Agent 2: 检索 Agent (Mock)
# ==========================================
def retrieval_agent(requirements):
    print(f"🔍 [Agent 2] 正在检索 {requirements['destination']} 的实时资讯...")
    # 模拟外部工具调用 (如 SerpAPI 或 携程)
    system_prompt = """
    你是一个信息检索助手。请为目的地生成一段模拟的搜索结果，包含当前天气、3个必去景点和大致物价。
    """
    prompt = f"目的地: {requirements['destination']}, 偏好: {requirements['preferences']}"
    return call_llm(system_prompt, prompt)

# ==========================================
# Agent 3: 路线规划 Agent (长链推理)
# ==========================================
def planning_agent(requirements, search_context):
    print("🗺️ [Agent 3] 正在规划行程...")
    system_prompt = """
    你是一个资深的旅行规划师。请基于需求和检索信息，进行长链推理：
    1. 考虑地理位置分布，减少折返。
    2. 根据预算筛选餐厅和住宿级别。
    3. 生成详细的每日行程（早/中/晚）。
    """
    user_content = f"[需求]: {json.dumps(requirements, ensure_ascii=False)}\n\n[外部信息]: {search_context}"
    return call_llm(system_prompt, user_content)

# ==========================================
# Agent 4: 审核 Agent
# ==========================================
def review_agent(requirements, itinerary):
    print("🧐 [Agent 4] 正在审核合理性...")
    system_prompt = """
    你是一个严格的行程审计员。检查行程是否满足用户所有偏好，是否存在逻辑矛盾。
    如果通过，请以 '【最终行程方案】' 开头输出美化后的文档。
    """
    user_content = f"[原始需求]: {json.dumps(requirements, ensure_ascii=False)}\n\n[生成行程]: {itinerary}"
    return call_llm(system_prompt, user_content)

def main():
    print("=== Multi-Agent Travel Planner MVP ===\n")
    user_input = "我想去西安玩3天，预算2500，喜欢历史古迹，希望能吃到地道的泡馍。"
    print(f"👤 用户需求: {user_input}\n")

    try:
        # 1. 提取需求
        reqs = requirement_agent(user_input)
        # 2. 获取上下文
        info = retrieval_agent(reqs)
        # 3. 生成初稿
        draft = planning_agent(reqs, info)
        # 4. 最终审核
        final_report = review_agent(reqs, draft)

        print("\n" + "="*30)
        print(final_report)
        print("="*30)

    except Exception as e:
        print(f"程序运行过程中发生错误: {e}")

if __name__ == "__main__":
    main()
