import random
import time

def choose_my_destiny():
    print("==========================================")
    print("🔮 [운명의 선택기] 결정 장애를 치료해 드립니다! 🔮")
    print("==========================================")
    
    # 1. 고민거리 입력
    topic = input("\n 어떤 고민을 하고 계신가요? (예: 오늘 점심 뭐 먹지?): ").strip()
    if not topic:
        topic = "무엇이든 가능한 미래의 선택"

    # 2. 선택지 입력
    print("\n 고민 중인 선택지들을 입력해 주세요 (엔터만 치면 입력 끝):")
    options = []
    index = 1
    while True:
        choice = input(f" 선택지 {index}: ").strip()
        if not choice:
            if len(options) < 2:
                print(" ⚠️ 최소 2개 이상의 선택지를 입력해야 운명이 작동합니다!")
                continue
            break
        options.append(choice)
        index += 1

    # 3. 흥미진진한 뜸 들이기 (연출 효과)
    print(f"\n⚡ [{topic}]에 대한 우주의 기운을 모으는 중입니다...")
    dramatic_messages = [
        "🌌 차원의 벽을 넘어 미래를 관측하는 중...",
        "🎲 수만 가지의 평행우주를 계산 중...",
        "✨ 운명의 여신이 동전을 던지고 있습니다..."
    ]
    
    for msg in dramatic_messages:
        print(msg)
        time.sleep(1.2) # 연출을 위한 딜레이

    # 4. 결과 출력
    selected = random.choice(options)
    print("\n" + "="*42)
    print(f"🎉 운명이 당신에게 내린 최종 답은 바로...!")
    print(f"👉 【 {selected} 】 입니다!")
    print("="*42)
    print(" 더 이상의 고민은 사치일 뿐! 지금 바로 실행하세요. 😉\n")

if __name__ == "__main__":
    choose_my_destiny()
