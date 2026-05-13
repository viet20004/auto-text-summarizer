from groq import Groq

import os
from dotenv import load_dotenv
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def tom_tat_van_ban(noi_dung: str) -> str:
    prompt = f"""
Hãy tóm tắt đoạn văn bản sau theo định dạng:

📌 TÓM TẮT CHÍNH (3-5 câu ngắn gọn):
...

✅ ACTION ITEMS (việc cần làm):
- ...

🔑 TỪ KHOÁ QUAN TRỌNG:
...

=== NỘI DUNG ===
{noi_dung}
"""
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

# ---- CHẠY THỬ ----
van_ban = """
OpenAI vừa ra mắt GPT-4o với khả năng xử lý đa phương thức realtime, 
cho phép hội thoại bằng giọng nói tự nhiên với độ trễ cực thấp.
Google DeepMind công bố Gemini 2.0 Flash với tốc độ nhanh hơn 2 lần so với phiên bản trước,
hỗ trợ context window lên đến 1 triệu token.
Anthropic ra mắt Claude 4 với khả năng lập luận nâng cao và độ chính xác cao hơn trong các tác vụ phức tạp.
Meta phát hành LLaMA 4 mã nguồn mở, cho phép cộng đồng tự deploy và fine-tune.
Microsoft tích hợp Copilot sâu hơn vào Windows 11, hỗ trợ điều khiển toàn bộ hệ thống bằng ngôn ngữ tự nhiên.
Nvidia công bố chip Blackwell thế hệ mới, tăng hiệu suất training AI lên 4 lần so với H100.
Xu hướng Agentic AI đang bùng nổ — các AI Agent có khả năng tự lên kế hoạch,
sử dụng tool và hoàn thành task phức tạp mà không cần can thiệp của con người.
"""

ket_qua = tom_tat_van_ban(van_ban)
print(ket_qua)