#!/usr/bin/env python3
"""
LM Studio 연결 테스트 스크립트
- 모델 연결 테스트
- 모델 연결 테스트 결과 출력
- 모델 연결 테스트 결과 파일 저장
- 모델 연결 테스트 결과 파일 로드
- 모델 연결 테스트 결과 파일 삭제
- 모델 연결 테스트 결과 파일 이름 변경
- 모델 연결 테스트 결과 파일 확장자 변경
"""

import requests     # 네트워크 요청 (LM Studio API 호출)
import json         # 데이터 구조 변환 (JSON 형식 사용)
from config import Config, load_env_file  # 설정 관리

# LM Studio API 연결 테스트: 모델 연결 테스트
def test_lm_studio_connection():
    """
    LM Studio API 연결을 테스트합니다.
    """
    # 환경 변수 파일 로드
    load_env_file()
    
    url = Config.get_lm_studio_url()
    headers = {"Content-Type": "application/json"}
    
    # 간단한 테스트 메시지
    payload = {
        "messages": [
            {
                "role": "user",
                "content": "안녕하세요! 간단한 테스트입니다. 'Hello, how are you?'를 한국어로 번역해주세요."
            }
        ],
        "temperature": Config.get_temperature(),
        "max_tokens": 100,
        "stream": False
    }
    
    try:
        print("🔍 LM Studio 연결 테스트 중...")
        print(f"📡 API URL: {url}")
        
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            translated_text = result['choices'][0]['message']['content']
            print("✅ 연결 성공!")
            print(f"📝 번역 결과: {translated_text}")
            return True
        else:
            print(f"❌ 연결 실패: HTTP {response.status_code}")
            print(f"📄 응답 내용: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ LM Studio에 연결할 수 없습니다.")
        print("💡 다음 사항을 확인해주세요:")
        print("   1. LM Studio가 실행 중인지 확인")
        print("   2. API 서버가 시작되었는지 확인 (포트 1234)")
        print("   3. 모델이 로드되었는지 확인")
        return False
        
    except Exception as e:
        print(f"❌ 예상치 못한 오류: {str(e)}")
        return False

# 메인 실행: 프로그램 시작
if __name__ == "__main__":
    print("=" * 50)
    print("🚀 LM Studio 연결 테스트")
    print("=" * 50)
    
    success = test_lm_studio_connection()
    
    print("\n" + "=" * 50)
    if success:
        print("🎉 테스트 성공! PDF 번역을 진행할 수 있습니다.")
    else:
        print("⚠️  테스트 실패! LM Studio 설정을 확인해주세요.")
    print("=" * 50)
