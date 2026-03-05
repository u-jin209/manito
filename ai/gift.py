from ai.llm import ask_ai


# 선물 추천
def gift_ai(budget, relation):
    prompt = f"""
너는 센스 있는 마니또다.
{relation}에게 선물 할 수 있는 걸 아래 조건을 참고해서 대답해줘
실제로 있는 선물이면 좋겠어

조건:
- 예산: {budget}원
- 관계: {relation}
- 부담스럽지 않음
- 실용적
- 실제 존재 하는 물건
- 요즘 유행하는 물건

출력:
추천 물건을 뽑아서 5개 정도 예시 필요


반드시 관계({relation})에 어울리는 예시만 들어줘
그리고 답변은 간결하게 목록만 나오게 해줘

"""
    return ask_ai(prompt)



