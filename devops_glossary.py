#!/usr/bin/env python3
"""
DevOps/IT 전문 용어 사전 및 번역 가이드라인
"""

# DevOps 및 IT 전문 용어 사전 클래스 - 매개변수 DevOpsGlossary 설정
class DevOpsGlossary:
    """
    DevOps 및 IT 전문 용어 사전
    """
    # 주요 DevOps 용어 사전 - 매개변수 DEVOPS_TERMS 설정
    DEVOPS_TERMS = {
        # 컨테이너 및 가상화
        "container": "컨테이너 (애플리케이션과 그 실행 환경을 패키징한 기술)",
        "docker": "도커 (컨테이너 기술을 구현한 플랫폼)",
        "kubernetes": "쿠버네티스 (컨테이너 오케스트레이션 플랫폼)",
        "virtualization": "가상화 (하나의 물리적 자원을 여러 개의 논리적 자원으로 분할하는 기술)",
        "VM": "가상 머신 (Virtual Machine, 가상화된 컴퓨터 환경)",
        
        # CI/CD
        "CI/CD": "CI/CD (지속적 통합/지속적 배포, Continuous Integration/Continuous Deployment)",
        "continuous integration": "지속적 통합 (코드 변경사항을 자동으로 빌드하고 테스트하는 과정)",
        "continuous deployment": "지속적 배포 (테스트된 코드를 자동으로 프로덕션에 배포하는 과정)",
        "pipeline": "파이프라인 (소프트웨어 개발부터 배포까지의 자동화된 과정)",
        "build": "빌드 (소스 코드를 실행 가능한 프로그램으로 변환하는 과정)",
        "deploy": "배포 (애플리케이션을 서버에 설치하고 실행하는 과정)",
        
        # 클라우드 및 인프라
        "cloud": "클라우드 (인터넷을 통해 접근 가능한 컴퓨팅 자원)",
        "infrastructure": "인프라 (애플리케이션 실행을 위한 기반 시스템)",
        "IaC": "IaC (Infrastructure as Code, 인프라를 코드로 관리하는 방식)",
        "microservices": "마이크로서비스 (작은 독립적인 서비스들로 구성된 아키텍처)",
        "monolith": "모놀리스 (하나의 큰 애플리케이션으로 구성된 아키텍처)",
        "serverless": "서버리스 (서버 관리 없이 코드만 실행하는 클라우드 컴퓨팅 모델)",
        
        # 모니터링 및 로깅
        "monitoring": "모니터링 (시스템 상태를 지속적으로 관찰하는 과정)",
        "logging": "로깅 (시스템 동작을 기록하는 과정)",
        "metrics": "메트릭 (시스템 성능을 측정하는 지표)",
        "alerting": "알림 (문제 발생 시 자동으로 알려주는 기능)",
        "dashboard": "대시보드 (시스템 상태를 한눈에 볼 수 있는 화면)",
        
        # 보안
        "security": "보안 (시스템과 데이터를 보호하는 조치)",
        "authentication": "인증 (사용자 신원을 확인하는 과정)",
        "authorization": "권한 부여 (사용자에게 적절한 권한을 부여하는 과정)",
        "encryption": "암호화 (데이터를 읽을 수 없게 변환하는 기술)",
        "vulnerability": "취약점 (보안상 문제가 될 수 있는 약점)",
        
        # 네트워킹
        "load balancer": "로드 밸런서 (트래픽을 여러 서버에 분산시키는 장치)",
        "API": "API (Application Programming Interface, 애플리케이션 간 통신 규약)",
        "endpoint": "엔드포인트 (API가 제공하는 특정 기능의 접근점)",
        "gateway": "게이트웨이 (다른 네트워크로의 진입점)",
        "proxy": "프록시 (클라이언트와 서버 사이의 중간 서버)",
        
        # 데이터베이스
        "database": "데이터베이스 (구조화된 데이터를 저장하는 시스템)",
        "backup": "백업 (데이터의 복사본을 만드는 과정)",
        "replication": "복제 (데이터를 여러 곳에 동일하게 저장하는 기술)",
        "migration": "마이그레이션 (데이터나 시스템을 다른 환경으로 이전하는 과정)",
        
        # 개발 도구
        "git": "깃 (버전 관리 시스템)",
        "repository": "저장소 (코드나 데이터를 저장하는 공간)",
        "branch": "브랜치 (코드의 독립적인 개발 라인)",
        "merge": "병합 (여러 브랜치의 코드를 하나로 합치는 과정)",
        "pull request": "풀 리퀘스트 (코드 변경사항을 검토하고 병합하기 위한 요청)",
        
        # 테스팅
        "unit test": "단위 테스트 (개별 함수나 모듈을 테스트하는 방법)",
        "integration test": "통합 테스트 (여러 컴포넌트가 함께 동작하는지 테스트하는 방법)",
        "end-to-end test": "E2E 테스트 (전체 시스템이 사용자 관점에서 올바르게 동작하는지 테스트하는 방법)",
        "test coverage": "테스트 커버리지 (코드가 테스트로 얼마나 검증되었는지를 나타내는 지표)",
        
        # 성능
        "performance": "성능 (시스템이 얼마나 빠르고 효율적으로 동작하는지)",
        "scalability": "확장성 (시스템이 증가하는 부하를 처리할 수 있는 능력)",
        "latency": "지연시간 (요청부터 응답까지 걸리는 시간)",
        "throughput": "처리량 (단위 시간당 처리할 수 있는 요청의 수)",
        "bottleneck": "병목 (시스템 성능을 제한하는 요소)",
        
        # 운영
        "maintenance": "유지보수 (시스템을 정상적으로 운영하기 위한 작업)",
        "upgrade": "업그레이드 (시스템을 더 새로운 버전으로 업데이트하는 과정)",
        "rollback": "롤백 (시스템을 이전 상태로 되돌리는 과정)",
        "disaster recovery": "재해 복구 (재해 발생 시 시스템을 복구하는 계획과 과정)",
        "incident": "사고 (시스템에 문제가 발생한 상황)",
        "post-mortem": "사후 분석 (사고 발생 후 원인과 대응을 분석하는 과정)"
    }
    
    # IT 일반 용어
    IT_TERMS = {
        "algorithm": "알고리즘 (문제를 해결하기 위한 단계별 절차)",
        "architecture": "아키텍처 (시스템의 전체적인 구조와 설계)",
        "framework": "프레임워크 (애플리케이션 개발을 위한 기반 구조)",
        "library": "라이브러리 (재사용 가능한 코드 모음)",
        "middleware": "미들웨어 (애플리케이션과 시스템 사이의 중간 소프트웨어)",
        "protocol": "프로토콜 (컴퓨터 간 통신 규약)",
        "syntax": "구문 (프로그래밍 언어의 문법 규칙)",
        "debugging": "디버깅 (프로그램의 오류를 찾고 수정하는 과정)",
        "optimization": "최적화 (성능을 향상시키기 위한 개선 작업)",
        "refactoring": "리팩토링 (코드의 구조를 개선하는 과정)"
    }
    
    @classmethod # 클래스 메서드 설정 - 매개변수 cls 설정
    def get_translation_guide(cls) -> str:
        """
        DevOps/IT 번역 가이드라인을 반환합니다.
        """
        return """
DevOps/IT 문서 번역 가이드라인:

1. **전문 용어 처리 원칙**:
   - 한국 IT 업계에서 널리 사용되는 용어 우선 사용
   - 새로운 개념은 한글 번역 + 원어 병기
   - 예: "Container (컨테이너)" 또는 "도커 (Docker)"

2. **초보자 친화적 번역**:
   - 복잡한 개념은 간단한 설명 추가
   - 추상적인 용어는 구체적인 예시 포함
   - 기술적 배경 지식이 없어도 이해할 수 있도록 번역

3. **문맥 유지**:
   - 원문의 기술적 정확성 보장
   - 논리적 흐름과 구조 유지
   - 전문가와 초보자 모두가 이해할 수 있는 수준

4. **일관성 유지**:
   - 동일한 용어는 일관되게 번역
   - 번역된 용어는 용어집을 참조하여 통일
   - 새로운 용어는 문서 내에서 일관되게 사용

5. **가독성 향상**:
   - 자연스러운 한국어 표현 사용
   - 긴 문장은 적절히 분리
   - 불필요한 영어 단어 남용 지양
"""

    @classmethod # 클래스 메서드 설정 - 매개변수 cls 설정
    def get_term(cls, english_term: str) -> str:
        """
        영어 용어에 대한 한국어 번역을 반환합니다.
        
        Args:
            english_term: 영어 용어
            
        Returns:
            한국어 번역 (없으면 원어 반환)
        """
        term_lower = english_term.lower() # 영어 용어 소문자 변환 - 매개변수 english_term 설정
        
        # DevOps 용어에서 검색
        if term_lower in cls.DEVOPS_TERMS:
            return cls.DEVOPS_TERMS[term_lower] # DevOps 용어 사전 반환 - 매개변수 term_lower 설정
        
        # IT 일반 용어에서 검색
        if term_lower in cls.IT_TERMS:
            return cls.IT_TERMS[term_lower] # IT 용어 사전 반환 - 매개변수 term_lower 설정
        
        # 없으면 원어 반환
        return english_term # 원어 반환 - 매개변수 english_term 설정

    @classmethod # 클래스 메서드 설정 - 매개변수 cls 설정
    def get_all_terms(cls) -> dict: # 모든 용어 사전 반환 함수 - 매개변수 cls 설정
        """
        모든 용어 사전을 반환합니다.
        
        Returns:
            전체 용어 사전
        """
        all_terms = {} # 모든 용어 사전 초기화
        all_terms.update(cls.DEVOPS_TERMS) # DevOps 용어 사전 추가
        all_terms.update(cls.IT_TERMS) # IT 용어 사전 추가
        return all_terms

def print_glossary(): # 용어 사전 출력 함수 - 매개변수 print_glossary 설정
    """
    용어 사전을 출력합니다.
    """
    print("=" * 60)
    print("📚 DevOps/IT 전문 용어 사전")
    print("=" * 60)
    
    # DevOpsGlossary 인스턴스 생성
    glossary = DevOpsGlossary()
    # 모든 용어 사전 반환
    all_terms = glossary.get_all_terms()
    # 모든 용어 사전 출력
    for english, korean in all_terms.items():
        print(f"🔸 {english} → {korean}")
    # 번역 가이드라인 출력
    print("\n" + "=" * 60)
    print("📖 번역 가이드라인") # 번역 가이드라인 출력
    print("=" * 60) # 번역 가이드라인 출력
    # 번역 가이드라인 출력
    print(glossary.get_translation_guide())

if __name__ == "__main__": # 메인 함수 - 매개변수 __name__ 설정
    print_glossary() # 용어 사전 출력
