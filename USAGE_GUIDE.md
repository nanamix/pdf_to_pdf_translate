# DevOps/IT PDF 번역 도구 사용 가이드

## 🚀 빠른 시작

### 1단계: LM Studio 설정

1. **LM Studio 다운로드 및 설치**
   - [LM Studio 공식 사이트](https://lmstudio.ai/)에서 다운로드
   - macOS, Windows, Linux 지원

2. **한국어 지원 모델 로드**
   - 추천 모델: Llama-2, Mistral, CodeLlama, openai/gpt-oss-20b 등
   - 모델 크기: 7B 이상 권장 (번역 품질 향상)

3. **API 서버 시작**
   - LM Studio에서 모델 로드 후 "Start Server" 클릭
   - 기본 포트: 1234
   - API 서버가 실행되면 터미널에 URL 표시

### 2단계: 의존성 설치

```bash
pip install -r requirements.txt
```

### 3단계: 연결 테스트

```bash
python test_connection.py
```

✅ 성공 메시지가 나오면 준비 완료!

### 4단계: PDF 번역 실행

```bash
python main.py
```

## 📋 상세 사용법

### 기본 번역

1. **입력 파일 준비**
   - `input.pdf` 파일을 프로젝트 디렉토리에 배치
   - 영어로 된 DevOps/IT 관련 PDF 파일

2. **번역 실행**

```bash
python main.py
```

3. **결과 확인**
   - `devops_translated_output.pdf` 파일 생성
   - 전문 용어에 대한 설명이 포함된 초보자 친화적 번역

### 배치 번역

여러 PDF 파일을 한 번에 번역:

```bash
python batch_translate.py
```

- 입력 디렉토리 지정
- 출력 디렉토리 지정
- 파일 패턴 설정 가능

### 커스텀 번역

```python
from main import PDFTranslator

# 번역기 초기화
translator = PDFTranslator()

# 특정 파일 번역
translator.translate_pdf("my_document.pdf", "translated_document.pdf")
```

## 🎯 DevOps/IT 특화 기능

### 전문 용어 처리

- **컨테이너 기술**: Docker → 도커 (컨테이너 기술을 구현한 플랫폼)
- **오케스트레이션**: Kubernetes → 쿠버네티스 (컨테이너 오케스트레이션 플랫폼)
- **CI/CD**: CI/CD (지속적 통합/지속적 배포, Continuous Integration/Continuous Deployment)
- **마이크로서비스**: 마이크로서비스 (작은 독립적인 서비스들로 구성된 아키텍처)

### 초보자 친화적 번역

- 복잡한 IT 개념에 대한 간단한 설명 추가
- 전문 용어는 한글 번역 + 원어 병기
- 기술적 배경 지식이 없어도 이해 가능

### 코드 블록 인식

- 명령어와 코드 예제를 별도 스타일로 처리
- 파일명, 경로명, URL 등은 원문 그대로 유지
- 버전 번호, 숫자, 수식 등은 변경하지 않음

## 🔧 설정 옵션

### LM Studio API 설정

```python
# 기본 설정
translator = PDFTranslator()

# 커스텀 URL 설정
translator = PDFTranslator("http://localhost:8080/v1/chat/completions")
```

### 번역 파라미터 조정

```python
# main.py에서 수정 가능
payload = {
    "temperature": 0.2,  # 번역 일관성 (0.1-0.3 권장)
    "max_tokens": 4000,  # 최대 토큰 수
    "stream": False # 스트리밍 여부 - 매개변수 stream 설정
}
```

## 📊 번역 품질 향상 팁

### 1. 모델 선택

- **7B 모델**: 기본적인 번역 가능, 빠른 처리 (메모리 사용량 적음)
- **13B 모델**: 더 정확한 번역, 전문 용어 처리 우수 (메모리 사용량 증가)
- **20B 모델**: 더 정확한 번역, 전문 용어 처리 우수 (메모리 사용량 증가)
- **코드 특화 모델**: 프로그래밍 관련 문서에 최적화 (메모리 사용량 증가)

### 2. 프롬프트 최적화

현재 프롬프트는 DevOps/IT 특화로 설계되어 있습니다:

- 전문 용어 사전 활용
- 초보자 친화적 설명 포함
- 코드 블록 인식

### 3. 문서 전처리

- 이미지 PDF는 텍스트 추출이 어려울 수 있음
- 스캔된 PDF는 OCR 도구 사용 권장
- 복잡한 레이아웃은 번역 후 수동 검토 필요

## 🐛 문제 해결

### LM Studio 연결 오류

```markdown
❌ LM Studio에 연결할 수 없습니다.
```

**해결 방법**:

1. LM Studio가 실행 중인지 확인
2. API 서버가 시작되었는지 확인
3. 포트 1234가 사용 가능한지 확인
4. 방화벽 설정 확인

### PDF 텍스트 추출 실패

```markdown
❌ PDF에서 추출된 텍스트가 없습니다.
```

**해결 방법**:

1. PDF가 텍스트 기반인지 확인
2. 이미지 PDF인 경우 OCR 도구 사용
3. PDF 파일이 손상되지 않았는지 확인

### 번역 품질 개선

**번역이 부정확한 경우**:

1. 더 큰 모델 사용 (7B → 13B)
2. temperature 값을 0.1로 낮춤
3. 프롬프트에 특정 도메인 정보 추가

## 📁 파일 구조

```markdown
pdf_to_pdf_translate/
├── main.py                      # 메인 번역 로직
├── devops_glossary.py           # DevOps/IT 전문 용어 사전
├── test_connection.py           # LM Studio 연결 테스트
├── batch_translate.py           # 배치 번역 도구
├── requirements.txt             # 의존성 패키지
├── README.md                    # 기본 사용법
├── USAGE_GUIDE.md               # 상세 사용 가이드 (이 파일)
├── input.pdf                    # 입력 PDF 파일
├── devops_translated_output.pdf # 출력 PDF 파일
├── .env                         # 환경 변수 파일
├── .env.template                # 환경 변수 템플릿 파일
├── .vscode                      # 코드 편집기 설정 파일
├── .gitignore                   # 버전 관리 무시 파일
```

## 🎨 고급 기능

### 용어 사전 확장

```python
from devops_glossary import DevOpsGlossary # 용어 사전 관리 - 매개변수 DevOpsGlossary 설정

# 새로운 용어 추가
DevOpsGlossary.DEVOPS_TERMS["new_term"] = "새로운 용어 (설명)" # 새로운 용어 추가 - 매개변수 new_term 설정

# 용어 검색
translation = DevOpsGlossary.get_term("docker") # 용어 검색 - 매개변수 docker 설정
print(translation)  # "도커 (컨테이너 기술을 구현한 플랫폼)"
```

### 커스텀 번역 스타일

```python
# main.py의 create_pdf_from_text 메서드 수정
# 폰트 크기, 스타일, 레이아웃 등 조정 가능
```

## 📈 성능 최적화

### 처리 속도 향상

1. **모델 크기 조정**: 7B 모델이 13B, 20B 모델보다 빠름 (메모리 사용량 적음)
2. **텍스트 청크 분할**: 긴 문서는 여러 부분으로 나누어 처리 (메모리 사용량 적음)
3. **병렬 처리**: 여러 파일을 동시에 처리 (메모리 사용량 증가)

### 메모리 사용량 최적화

1. **텍스트 청크 크기 조정**: max_tokens 값 조정 (메모리 사용량 증가)
2. **불필요한 로그 제거**: 로깅 레벨 조정 (메모리 사용량 적음)
3. **임시 파일 정리**: 처리 후 임시 파일 삭제 (메모리 사용량 적음)

## 🤝 기여하기

### 버그 리포트

문제가 발생하면 다음 정보를 포함하여 리포트해주세요:

- 사용 중인 모델과 버전
- 입력 PDF 파일 정보
- 오류 메시지 전체
- 시스템 환경 정보

### 기능 제안

새로운 기능이나 개선사항을 제안해주세요:

- 추가 전문 용어
- 번역 스타일 개선
- 새로운 출력 형식
- 성능 최적화 방안

## 📄 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다.

---

**💡 팁**: 처음 사용하시는 분은 `python devops_glossary.py`를 실행하여 전문 용어 사전을 먼저 확인해보세요!
