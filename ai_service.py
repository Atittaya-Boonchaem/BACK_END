# import ollama

# # ตั้งค่าโมเดลที่คุณโหลดมา
# MODEL_NAME = "thiagomoraes/medgemma-4b-it:Q4_K_S"

# def chat_medgemma(prompt: str):
#     try:
#         # สั่งให้ AI ตอบ (Stream=False คือรอตอบทีเดียวจบ)
#         response = ollama.chat(model=MODEL_NAME, messages=[
#             {
#                 'role': 'system',
#                 'content': 'You are a helpful medical assistant. You provide information but NOT diagnosis. Always advise to consult a doctor.'
#             },
#             {
#                 'role': 'user',
#                 'content': prompt
#             },
#         ])
#         return response['message']['content']
#     except Exception as e:
#         return f"เกิดข้อผิดพลาดจาก AI: {str(e)}"




# import ollama

# MODEL_NAME = "thiagomoraes/medgemma-4b-it:Q4_K_S"

# def chat_medgemma(messages: list): # ใช้ list เพื่อรองรับประวัติการคุยต่อเนื่อง
#     try:
#         # เพิ่มคำสั่งให้ AI รู้ว่าแสดงรูปผ่าน Markdown ได้
#         system_instruction = {
#             'role': 'system',
#             'content': (
#                 "You are a medical assistant. You can use Markdown to show images if relevant. "
#                 "For example: ![description](url). But prioritize safety and consult a doctor."
#             )
#         }
        
#         # แทรกคำสั่งระบบเข้าไปในประวัติการคุย
#         full_messages = [system_instruction] + [m for m in messages if m['role'] != 'system']

#         response = ollama.chat(model=MODEL_NAME, messages=full_messages)
#         return response['message']['content']
#     except Exception as e:
#         return f"เกิดข้อผิดพลาดจาก AI: {str(e)}"


import ollama

# ตั้งค่าโมเดลที่คุณโหลดมา
MODEL_NAME = "thiagomoraes/medgemma-4b-it:Q4_K_S"

def chat_medgemma(messages: list): # ใช้ list เพื่อรองรับประวัติการคุยต่อเนื่อง
    try:
        # เพิ่มคำสั่งให้ AI รู้ว่าแสดงรูปผ่าน Markdown ได้
        system_instruction = {
            'role': 'system',
            'content': (
                "You are a medical assistant. You can use Markdown to show images if relevant. "
                "For example: ![description](url). But prioritize safety and consult a doctor."
            )
        }
        
        # แทรกคำสั่งระบบเข้าไปในประวัติการคุย โดยไม่ให้มี system ซ้ำซ้อน
        full_messages = [system_instruction] + [m for m in messages if m['role'] != 'system']

        response = ollama.chat(model=MODEL_NAME, messages=full_messages)
        return response['message']['content']
    except Exception as e:
        return f"เกิดข้อผิดพลาดจาก AI: {str(e)}"