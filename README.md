# DevOps/IT PDF 번역 도구 (LM Studio 연동)

LM Studio를 이용하여 **DevOps 및 IT 관련 영어 PDF**를 **초보자 친화적인 한국어**로 번역하고 새로운 PDF로 저장하는 도구입니다.

## 🎯 특화 기능

- **DevOps/IT 전문 용어 사전**: 100+ 개의 전문 용어에 대한 정확한 한국어 번역
- **초보자 친화적 번역**: 복잡한 IT 개념을 쉽게 이해할 수 있도록 설명 포함
- **전문 용어 병기**: 한글 번역과 함께 원어를 괄호 안에 표시
- **코드 블록 인식**: 명령어와 코드 예제를 별도 스타일로 처리

## 🚀 주요 기능

- **PDF 텍스트 추출**: pdfplumber를 사용하여 PDF에서 텍스트 추출
- **AI 번역**: LM Studio의 로컬 LLM 모델을 통한 영어 → 한국어 번역
- **PDF 생성**: 번역된 텍스트를 새로운 PDF로 변환
- **로깅**: 상세한 진행 상황 및 오류 로그 제공

## 📋 사전 요구사항

1. **Python 3.7+** 설치
2. **LM Studio** 설치 및 실행
3. **한국어 지원 LLM 모델** 로드 (예: Llama-2, Mistral 등)

## 🔧 설치 방법

1. **의존성 패키지 설치**:

```bash
pip install -r requirements.txt
```

2. **LM Studio 설정**:

   - LM Studio 실행
   - 한국어 지원 모델 로드
   - API 서버 시작 (기본 포트: 1234)

## 🎯 사용 방법

### 1. 기본 사용법

```bash
python main.py
```

- `input.pdf` 파일을 현재 디렉토리에 배치
- 번역된 결과는 `devops_translated_output.pdf`로 저장
- **DevOps/IT 특화 번역**으로 전문 용어에 대한 설명이 포함됩니다

### 2. 설정 확인 및 변경

```bash
python config.py
```

- 현재 설정을 확인하고 환경 변수 템플릿 파일을 생성합니다
- `.env.template` 파일을 `.env`로 복사하고 값을 수정하여 설정을 변경할 수 있습니다

### 3. 용어 사전 확인

```bash
python devops_glossary.py
```

- DevOps/IT 전문 용어 사전과 번역 가이드라인을 확인할 수 있습니다

### 4. 커스텀 사용법

```python
from main import PDFTranslator

# 번역기 초기화 (기본 설정 사용)
translator = PDFTranslator()

# 커스텀 URL로 번역기 초기화
translator = PDFTranslator("http://localhost:8080/v1/chat/completions")

# DevOps/IT 특화 PDF 번역 실행
translator.translate_pdf("input.pdf", "output.pdf")
```

## ⚙️ 설정 옵션

### LM Studio API 설정

- 기본 URL: `http://localhost:1234/v1/chat/completions`
- 환경 변수 `LM_STUDIO_URL`로 언제든지 변경 가능
- `.env` 파일을 통해 설정 관리

### 번역 파라미터

- `temperature`: 0.2 (DevOps/IT 번역 일관성 유지)
- `max_tokens`: 4000 (최대 토큰 수)
- **DevOps 특화 프롬프트** 사용으로 전문 용어 정확성 향상

## 📁 파일 구조

```markdown
pdf_to_pdf_translate/
├── main.py                    # DevOps/IT 특화 번역 로직
├── config.py                  # 설정 관리 (환경 변수, API URL 등)
├── devops_glossary.py         # DevOps/IT 전문 용어 사전
├── test_connection.py         # LM Studio 연결 테스트
├── batch_translate.py         # 배치 번역 도구
├── requirements.txt           # 의존성 패키지
├── README.md                 # 사용법 설명
├── .env.template             # 환경 변수 템플릿 파일
├── .env                      # 환경 변수 설정 파일 (사용자 생성)
├── input.pdf                 # 입력 PDF 파일 (사용자 제공)
└── devops_translated_output.pdf # 출력 PDF 파일 (자동 생성)
```

## 🔍 문제 해결

### 1. LM Studio 연결 오류

```markdown
❌ 오류 발생: LM Studio에 연결할 수 없습니다.
```

**해결 방법**:

- LM Studio가 실행 중인지 확인
- API 서버가 시작되었는지 확인 (포트 1234)
- 방화벽 설정 확인

### 2. PDF 텍스트 추출 실패

```markdown
❌ 오류 발생: PDF에서 추출된 텍스트가 없습니다.
```

**해결 방법**:

- PDF가 텍스트 기반인지 확인 (이미지 PDF는 지원하지 않음)
- PDF 파일이 손상되지 않았는지 확인

### 3. 번역 품질 개선

- 더 큰 모델 사용 (예: 7B → 13B)
- temperature 값을 0.1로 낮춰서 일관성 향상
- 프롬프트 수정으로 특정 도메인 최적화

## 🎨 고급 기능

### 커스텀 번역 프롬프트

```python
# 특정 도메인에 맞는 번역
translator = PDFTranslator()
translated_text = translator.translate_text(
    text, 
    source_lang="English", 
    target_lang="Korean"
)
```

### 배치 처리

```python
import os

translator = PDFTranslator()
pdf_files = [f for f in os.listdir('.') if f.endswith('.pdf')]

for pdf_file in pdf_files:
    if pdf_file != 'translated_output.pdf':
        output_file = f"translated_{pdf_file}"
        translator.translate_pdf(pdf_file, output_file)
```

## 📝 로그 확인

프로그램 실행 시 상세한 로그가 출력됩니다:

```bash
2024-01-01 12:00:00 - INFO - === PDF 번역 프로세스 시작 ===
2024-01-01 12:00:01 - INFO - PDF 텍스트 추출 시작: input.pdf
2024-01-01 12:00:02 - INFO - 페이지 1 처리 중...
2024-01-01 12:00:03 - INFO - 번역 시작...
2024-01-01 12:00:10 - INFO - 번역 완료
2024-01-01 12:00:11 - INFO - PDF 생성 완료
2024-01-01 12:00:11 - INFO - === PDF 번역 프로세스 완료 ===
```

## 🤝 기여하기

버그 리포트나 기능 제안은 언제든 환영합니다!

## 📄 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다.
