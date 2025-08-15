import pdfplumber   # pdf 파일 읽기 (pdf 파일 읽기 / 텍스트 추출)
import requests     # 네트워크 요청 (LM Studio API 호출)
import json         # 데이터 구조 변환 (JSON 형식 사용)
import logging      # 로깅 (로깅 레벨, 형식 설정)
from reportlab.lib.pagesizes import letter, A4  # 페이지 크기 (A4 사용)
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Preformatted,
    ListFlowable, ListItem, PageBreak,
)  # PDF 생성 (한글 폰트 사용)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle  # 스타일 (한글 폰트 사용)
from reportlab.pdfbase import pdfmetrics  # 폰트 (한글 폰트 사용)
from reportlab.pdfbase.ttfonts import TTFont  # 폰트 (한글 폰트 사용)
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import Preformatted
import os  # 파일 시스템 작업 - 매개변수 os 설정
import time  # 휴지 및 쿨다운을 위한 시간 모듈
import glob  # 폰트 자동 탐색을 위한 glob 모듈
from typing import Optional  # 타입 힌트 - 매개변수 Optional 설정
from config import Config, load_env_file  # 설정 관리 - 매개변수 Config 설정 - 매개변수 load_env_file 설정

# 로깅 설정: 로깅 레벨, 형식
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)    # 로깅 인스턴스 (logger 인스턴스 생성)

# PDF 번역기 클래스 (PDF 번역기 클래스 / LM Studio API 엔드포인트 URL 설정)
class PDFTranslator:
    """
    PDF 번역기 클래스
    
    Attributes:
        lm_studio_url: LM Studio API 엔드포인트 URL
    """
    # 초기화 (LM Studio API 엔드포인트 URL 설정) - 매개변수 lm_studio_url 설정
    def __init__(self, lm_studio_url: str = None):
        """
        PDF 번역기 초기화
        
        Args:
            lm_studio_url: LM Studio API 엔드포인트 URL (None이면 설정에서 가져옴)
        """
        # 환경 변수 파일 로드
        load_env_file()
        
        # LM Studio URL 설정
        if lm_studio_url is None:
            # 환경 변수 파일 로드 - 매개변수 lm_studio_url 설정
            self.lm_studio_url = Config.get_lm_studio_url()
        else:
            # 매개변수 lm_studio_url 설정
            self.lm_studio_url = lm_studio_url
            
        # 헤더 설정
        self.headers = {
            "Content-Type": "application/json"  # 헤더 설정
        }
        
    # PDF 텍스트 추출: pdfplumber 사용(pdf 파일 읽기 / 텍스트 추출) - 매개변수 pdf_path 설정
    def extract_text_from_pdf(self, pdf_path: str) -> str:
        """
        PDF에서 텍스트 추출
        
        Args:
            pdf_path: PDF 파일 경로
            
        Returns:
            추출된 텍스트
        """
        try:
            # 로깅 정보 출력 = "PDF 텍스트 추출 시작: {pdf_path}"
            logger.info(f"PDF 텍스트 추출 시작: {pdf_path}")
            # 텍스트 초기화
            text = ""  # 텍스트 초기화
            # PDF 파일 열기 - 매개변수 pdf 설정
            with pdfplumber.open(pdf_path) as pdf:  # PDF 파일 열기
                for page_num, page in enumerate(pdf.pages, 1):  # 페이지 번호 처리
                    logger.info(f"페이지 {page_num} 처리 중...")  # 페이지 번호 처리 로깅
                    page_text = page.extract_text()  # 페이지 텍스트 추출
                    if page_text:
                        text += page_text + "\n\n"  # 텍스트 추가
            # 로깅 정보 출력 = "텍스트 추출 완료. 총 {len(text)} 문자"
            logger.info(f"텍스트 추출 완료. 총 {len(text)} 문자")  # 텍스트 추출 완료 로깅
            return text.strip()  # 텍스트 반환
        # 예외 처리 - 매개변수 e 설정
        except Exception as e:
            logger.error(f"PDF 텍스트 추출 실패: {str(e)}")  # 로깅 정보 출력 = "PDF 텍스트 추출 실패: {str(e)}"
            raise  # 예외 발생 시 예외 발생
    
    # DevOps/IT 도메인에 특화된 번역 프롬프트 생성: 매개변수 text 설정 - 매개변수 text 설정
    def get_devops_translation_prompt(self, text: str) -> str:
        """
        DevOps/IT 도메인에 특화된 번역 프롬프트 생성
        
        Args:
            text: 번역할 텍스트
            
        Returns:
            DevOps 특화 번역 프롬프트
        """
        return f"""당신은 DevOps와 IT 분야의 전문 번역가입니다. 다음 영어 텍스트를 한국어로 번역해주세요.

번역 시 다음 가이드라인을 엄격히 따라주세요:

1. **초보자 친화적 번역**:
   - 복잡한 IT 개념을 쉽게 이해할 수 있도록 설명
   - 전문 용어는 한글로 번역하되, 필요시 원어를 괄호 안에 병기
   - 예: "Container (컨테이너)" 또는 "Docker (도커)"

2. **DevOps/IT 전문 용어 처리**:
   - 기술 용어는 한국 IT 업계에서 널리 사용되는 용어로 번역
   - 새로운 개념은 간단한 설명을 추가
   - 예: "CI/CD" → "CI/CD (지속적 통합/지속적 배포)"
   - 예: "Microservices" → "마이크로서비스 (작은 독립적인 서비스들)"

3. **문맥 유지**:
   - 원문의 의미를 정확히 전달
   - 문단 구조와 논리적 흐름 유지
   - 기술적 설명의 정확성 보장

4. **가독성 향상**:
   - 자연스러운 한국어 표현 사용
   - 긴 문장은 적절히 분리
   - 불필요한 영어 단어 남용 지양

5. **특별 주의사항**:
   - 코드 예제나 명령어는 그대로 유지
   - 파일명, 경로명, URL 등은 원문 그대로 유지
   - 버전 번호, 숫자, 수식 등은 변경하지 않음

원문:
{text}

번역:"""

    # 긴 텍스트를 청크로 나누어 반환: 매개변수 text 설정 - 매개변수 max_chunk_size 설정
    def split_text_into_chunks(self, text: str, max_chunk_size: int = 3000) -> list:
        """
        긴 텍스트를 청크로 나누어 반환합니다.
        
        Args:
            text: 나눌 텍스트
            max_chunk_size: 최대 청크 크기 (문자 수)
            
        Returns:
            텍스트 청크 리스트
        """
        if len(text) <= max_chunk_size:
            return [text]
        
        chunks = []
        current_chunk = ""
        sentences = text.split('. ')
        
        for sentence in sentences:
            # 문장이 너무 길면 단어 단위로 분할
            if len(sentence) > max_chunk_size:
                words = sentence.split(' ')
                temp_chunk = ""
                
                for word in words:
                    if len(temp_chunk + word) < max_chunk_size:
                        temp_chunk += word + " "
                    else:
                        if temp_chunk:
                            chunks.append(temp_chunk.strip())
                        temp_chunk = word + " "
                
                if temp_chunk:
                    current_chunk += temp_chunk
            else:
                # 현재 청크에 문장을 추가할 수 있는지 확인
                if len(current_chunk + sentence) < max_chunk_size:
                    current_chunk += sentence + ". "
                else:
                    if current_chunk:
                        chunks.append(current_chunk.strip())
                    current_chunk = sentence + ". "
        
        # 마지막 청크 추가
        if current_chunk:
            chunks.append(current_chunk.strip())
        
        return chunks

    # 텍스트 번역: LM Studio API 사용 + 프롬프트 구성 + 번역 옵션 설정 (LM Studio API 사용 + 프롬프트 구성 + 번역 옵션 설정)
    def translate_text(self, text: str, source_lang: str = "English", target_lang: str = "Korean", resume_cache_dir: Optional[str] = None) -> str:
        """
        LM Studio를 사용하여 텍스트 번역 (DevOps/IT 특화, 청크 단위 처리)
        - 디스크 캐시를 활용해 중단 후 재개(resume) 가능
        
        Args:
            text: 번역할 텍스트
            source_lang: 원본 언어
            target_lang: 대상 언어
            resume_cache_dir: 청크 캐시 디렉토리 경로 (예: .cache/book_name)
            
        Returns:
            번역된 텍스트
        """
        try:
            logger.info("DevOps/IT 특화 번역 시작...")
            
            # 텍스트를 청크로 분할
            chunks = self.split_text_into_chunks(text, Config.get_chunk_size())
            logger.info(f"텍스트를 {len(chunks)}개의 청크로 분할했습니다.")
            
            translated_chunks = []

            # 재개 모드: 캐시 디렉토리 준비 및 기존 번역 청크 로드
            cached_indices = set()
            if resume_cache_dir:
                try:
                    os.makedirs(resume_cache_dir, exist_ok=True)
                    existing_files = sorted(
                        [f for f in os.listdir(resume_cache_dir) if f.startswith("chunk_") and f.endswith(".txt")]
                    )
                    for fname in existing_files:
                        try:
                            idx = int(fname.replace("chunk_", "").replace(".txt", ""))
                        except Exception:
                            continue
                        if 1 <= idx <= len(chunks):
                            with open(os.path.join(resume_cache_dir, fname), "r", encoding="utf-8") as rf:
                                translated_chunks.append(rf.read())
                            cached_indices.add(idx)
                    if cached_indices:
                        logger.info(f"재개 모드: 기존 번역 청크 {len(cached_indices)}개 감지.")
                except Exception as cache_err:
                    logger.warning(f"캐시 초기화 경고: {str(cache_err)}")
            
            processed_in_this_run = 0
            max_per_run = Config.get_max_chunks_per_run()
            for i, chunk in enumerate(chunks, 1):
                # 캐시에 이미 존재하는 청크는 건너뜀
                if resume_cache_dir and i in cached_indices:
                    logger.info(f"청크 {i}는 캐시에 존재하여 건너뜁니다.")
                    continue

                # 1회 실행 처리 제한 (0이면 제한 없음)
                if max_per_run and processed_in_this_run >= max_per_run:
                    logger.info(f"이번 실행에서 최대 처리 청크 수({max_per_run})에 도달하여 중단합니다.")
                    break

                logger.info(f"청크 {i}/{len(chunks)} 번역 중... (길이: {len(chunk)} 문자)")
                
                # DevOps 특화 번역 프롬프트 사용
                prompt = self.get_devops_translation_prompt(chunk)

                payload = {
                    "messages": [
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    "temperature": Config.get_temperature(),  # 설정에서 가져옴
                    "max_tokens": Config.get_max_tokens(),    # 설정에서 가져옴
                    "stream": False
                }
                
                response = requests.post(self.lm_studio_url, headers=self.headers, json=payload, timeout=Config.get_timeout())
                
                if response.status_code == 200:
                    result = response.json()
                    translated_chunk = result['choices'][0]['message']['content']
                    translated_chunks.append(translated_chunk)
                    # 캐시에 저장
                    if resume_cache_dir:
                        try:
                            with open(os.path.join(resume_cache_dir, f"chunk_{i:04d}.txt"), "w", encoding="utf-8") as wf:
                                wf.write(translated_chunk)
                        except Exception as write_err:
                            logger.warning(f"청크 {i} 캐시 저장 경고: {str(write_err)}")
                    logger.info(f"청크 {i} 번역 완료")
                    processed_in_this_run += 1

                    # 청크 간 휴지
                    sleep_ms = Config.get_chunk_sleep_ms()
                    if sleep_ms > 0:
                        time.sleep(sleep_ms / 1000.0)

                    # 주기적 쿨다운
                    every = Config.get_cooldown_every()
                    cool_s = Config.get_cooldown_seconds()
                    if every > 0 and cool_s > 0 and (i % every == 0):
                        logger.info(f"쿨다운 시작: {cool_s}초 대기 (청크 {i} 처리 후)")
                        time.sleep(cool_s)
                else:
                    logger.error(f"청크 {i} API 호출 실패: {response.status_code} - {response.text}")
                    raise Exception(f"번역 API 호출 실패: {response.status_code}")
            
            # 번역된 청크들을 합치기 (캐시 존재 시 디스크 순서대로 결합 보장)
            if resume_cache_dir:
                pieces = []
                for idx in range(1, len(chunks) + 1):
                    fpath = os.path.join(resume_cache_dir, f"chunk_{idx:04d}.txt")
                    if os.path.exists(fpath):
                        with open(fpath, "r", encoding="utf-8") as rf:
                            pieces.append(rf.read())
                translated_text = "\n\n".join(pieces)
                # 결합본 저장
                try:
                    with open(os.path.join(resume_cache_dir, "combined.txt"), "w", encoding="utf-8") as cf:
                        cf.write(translated_text)
                except Exception as combine_err:
                    logger.warning(f"결합본 저장 경고: {str(combine_err)}")
            else:
                translated_text = "\n\n".join(translated_chunks)
            logger.info("DevOps 특화 번역 완료")
            return translated_text
                
        except requests.exceptions.ConnectionError:
            logger.error("LM Studio에 연결할 수 없습니다. LM Studio가 실행 중인지 확인해주세요.")
            raise
        except Exception as e:
            logger.error(f"번역 실패: {str(e)}")
            raise
    
    # 텍스트를 PDF로 변환: reportlab 사용(PDF 생성 / 텍스트 추가) - 매개변수 text 설정 - 매개변수 output_path 설정
    def create_pdf_from_text(self, text: str, output_path: str) -> None:
        """
        번역된 텍스트를 PDF로 변환 (DevOps/IT 문서 스타일)
        
        Args:
            text: PDF로 변환할 텍스트
            output_path: 출력 PDF 파일 경로
        """
        try:
            # 로깅 정보 출력 = "DevOps/IT 스타일 PDF 생성 시작: {output_path}"
            logger.info(f"DevOps/IT 스타일 PDF 생성 시작: {output_path}")
            
            # PDF 문서 생성 = SimpleDocTemplate(output_path, pagesize=Config.get_page_size())
            page_size = Config.get_page_size()
            if page_size == "A4":
                pagesize = A4
            elif page_size == "letter":
                pagesize = letter
            else:
                pagesize = A4  # 기본값
            doc = SimpleDocTemplate(output_path, pagesize=pagesize)
            # 스토리 초기화 = []
            story = []
            
            # 스타일 설정
            styles = getSampleStyleSheet()
            
            # 한글 폰트 등록: 사용자 지정 > 시스템 기본 > 내장 대체 순으로 시도
            font_registered = False
            font_name = "NanumGothic"
            code_font_name = None
            custom_font_path = Config.get_font_path()
            try:
                # 1) 환경변수로 직접 지정된 폰트 경로 우선
                if custom_font_path and os.path.exists(custom_font_path):
                    pdfmetrics.registerFont(TTFont(font_name, custom_font_path))
                    font_registered = True
                else:
                    # 2) 자동 탐색: NotoSansKR, NanumGothic -Regular 등 변형 포함
                    search_patterns = [
                        "/Library/Fonts/NanumGothic*.ttf",
                        os.path.expanduser("~/Library/Fonts/NanumGothic*.ttf"),
                        os.path.expanduser("~/Library/Fonts/NotoSansKR-*.ttf"),
                        "/Library/Fonts/NotoSansKR-*.ttf",
                    ]
                    candidate_files = []
                    for pat in search_patterns:
                        candidate_files.extend(glob.glob(pat))
                    # 우선순위: NotoSansKR-Regular, NanumGothic-Regular, 그 외 발견 순서
                    priority = ["NotoSansKR-Regular.ttf", "NanumGothic-Regular.ttf"]
                    candidate_files = sorted(
                        set(candidate_files),
                        key=lambda p: (0 if os.path.basename(p) in priority else 1, os.path.basename(p))
                    )
                    for path in candidate_files:
                        try:
                            pdfmetrics.registerFont(TTFont(font_name, path))
                            font_registered = True
                            break
                        except Exception:
                            continue
                # 코드용 폰트: 가능하면 고정폭 한글 폰트 우선, 없으면 본문 폰트
                for cname, cpath in (
                    ("NanumGothicCoding", "/Library/Fonts/NanumGothicCoding.ttf"),
                    ("NanumGothicCoding", os.path.expanduser("~/Library/Fonts/NanumGothicCoding.ttf")),
                ):
                    if os.path.exists(cpath):
                        pdfmetrics.registerFont(TTFont(cname, cpath))
                        code_font_name = cname
                        break
                if code_font_name is None:
                    # 한글 포함 코드 표시를 위해 기본 본문 폰트 우선 사용
                    code_font_name = font_name if font_registered else 'Courier'
            except Exception as fe:
                logger.warning(f"폰트 등록 경고: {fe}")

            if not font_registered:
                logger.warning("한글 폰트를 등록하지 못했습니다. 기본 폰트로 시도합니다. CJK 글리프가 깨질 수 있습니다.")

            # DevOps/IT 문서에 적합한 스타일 설정 - 매개변수 title_style 설정
            title_style = ParagraphStyle(
                'DevOpsTitle',
                parent=styles['Heading1'],
                fontName=font_name if font_registered else styles['Heading1'].fontName,
                fontSize=16,
                leading=20,
                spaceAfter=20,
                alignment=TA_CENTER  # 중앙 정렬
            )
            h2_style = ParagraphStyle(
                'DevOpsH2',
                parent=styles['Heading2'],
                fontName=font_name if font_registered else styles['Heading2'].fontName,
                fontSize=14,
                leading=18,
                spaceAfter=12,
            )
            h3_style = ParagraphStyle(
                'DevOpsH3',
                parent=styles['Heading3'],
                fontName=font_name if font_registered else styles['Heading3'].fontName,
                fontSize=13,
                leading=16,
                spaceAfter=8,
            )
            # 정상 스타일 설정 - 매개변수 normal_style 설정
            normal_style = ParagraphStyle(
                'DevOpsNormal',
                parent=styles['Normal'],
                fontName=font_name if font_registered else styles['Normal'].fontName,
                fontSize=Config.get_font_size(),
                leading=Config.get_leading(),
                spaceAfter=12,
                firstLineIndent=20
            )
            
            # 코드 스타일 설정 - 매개변수 code_style 설정
            code_style = ParagraphStyle(
                'DevOpsCode',
                parent=styles['Normal'],
                fontName=code_font_name,
                fontSize=10,
                leading=14,
                spaceAfter=8,
                leftIndent=30
            )
            
            # 제목 추가 - 매개변수 title 설정
            title = Paragraph("DevOps/IT 문서 번역본", title_style)
            story.append(title) # 스토리에 제목 추가
            story.append(Spacer(1, 20)) # 스토리에 스페이서 추가
            
            # Markdown 유사 문법 파싱: 헤더/목록/코드/일반 문단 처리
            import re, html

            def render_inline_md(s: str) -> str:
                # 이스케이프 후 일부 마크업을 허용 태그로 치환
                s = html.escape(s)
                # 굵게 **text**
                s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
                # 기울임 *text*
                s = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<i>\1</i>", s)
                # 인라인 코드 `code`
                s = re.sub(r"`([^`]+)`", rf"<font face='{code_font_name}'>\1</font>", s)
                # 줄바꿈 유지
                s = s.replace("\n", "<br/>")
                return s

            lines = text.splitlines()
            i = 0
            while i < len(lines):
                line = lines[i]
                if not line.strip():
                    i += 1
                    continue

                # 코드 블록 ```
                if line.strip().startswith("```"):
                    i += 1
                    code_lines = []
                    while i < len(lines) and not lines[i].strip().startswith("```"):
                        code_lines.append(lines[i])
                        i += 1
                    # 닫는 ``` 건너뜀
                    if i < len(lines) and lines[i].strip().startswith("```"):
                        i += 1
                    code_text = "\n".join(code_lines)
                    story.append(Preformatted(code_text, code_style))
                    story.append(Spacer(1, 6))
                    continue

                # 헤더 ###, ##, #
                m3 = re.match(r"^###\s+(.*)$", line)
                m2 = re.match(r"^##\s+(.*)$", line)
                m1 = re.match(r"^#\s+(.*)$", line)
                if m3:
                    story.append(Paragraph(render_inline_md(m3.group(1)), h3_style))
                    story.append(Spacer(1, 4))
                    i += 1
                    continue
                if m2:
                    story.append(Paragraph(render_inline_md(m2.group(1)), h2_style))
                    story.append(Spacer(1, 6))
                    i += 1
                    continue
                if m1:
                    story.append(Paragraph(render_inline_md(m1.group(1)), title_style))
                    story.append(Spacer(1, 8))
                    i += 1
                    continue

                # 인용문 >
                if line.lstrip().startswith('>'):
                    quote_lines = []
                    while i < len(lines) and lines[i].lstrip().startswith('>'):
                        quote_lines.append(lines[i].lstrip()[1:].lstrip())
                        i += 1
                    quote_text = "\n".join(quote_lines)
                    quote_style = ParagraphStyle(
                        'DevOpsQuote', parent=normal_style, leftIndent=24, textColor='#444444', spaceBefore=6, spaceAfter=6
                    )
                    story.append(Paragraph(render_inline_md(quote_text), quote_style))
                    continue

                # 목록 - 또는 *
                if re.match(r"^\s*[-\*]\s+", line):
                    items = []
                    while i < len(lines) and re.match(r"^\s*[-\*]\s+", lines[i]):
                        item_text = re.sub(r"^\s*[-\*]\s+", "", lines[i])
                        items.append(ListItem(Paragraph(render_inline_md(item_text), normal_style)))
                        i += 1
                    story.append(ListFlowable(items, bulletType='bullet', leftIndent=24))
                    story.append(Spacer(1, 4))
                    continue

                # 번호 목록 1. 2.
                if re.match(r"^\s*\d+\.\s+", line):
                    items = []
                    while i < len(lines) and re.match(r"^\s*\d+\.\s+", lines[i]):
                        item_text = re.sub(r"^\s*\d+\.\s+", "", lines[i])
                        items.append(ListItem(Paragraph(render_inline_md(item_text), normal_style)))
                        i += 1
                    story.append(ListFlowable(items, bulletType='1', leftIndent=24))
                    story.append(Spacer(1, 4))
                    continue

                # 일반 문단: 빈 줄까지 묶어서 하나의 문단으로
                para_lines = [line]
                i += 1
                while i < len(lines) and lines[i].strip() and not any([
                    lines[i].strip().startswith("```"),
                    re.match(r"^\s*[-\*]\s+", lines[i]) is not None,
                    re.match(r"^\s*\d+\.\s+", lines[i]) is not None,
                    lines[i].lstrip().startswith('>'),
                    re.match(r"^#{1,3}\s+", lines[i]) is not None,
                ]):
                    para_lines.append(lines[i])
                    i += 1
                para_text = "\n".join(para_lines)
                story.append(Paragraph(render_inline_md(para_text), normal_style))
                story.append(Spacer(1, 6))
            
            # PDF 빌드 - 매개변수 doc 설정
            doc.build(story) # 문서 빌드
            # 로깅 정보 출력 = "DevOps/IT 스타일 PDF 생성 완료"
            logger.info("DevOps/IT 스타일 PDF 생성 완료")

        # 예외 처리 - 매개변수 e 설정
        except Exception as e:
            logger.error(f"PDF 생성 실패: {str(e)}") # 로깅 정보 출력 = "PDF 생성 실패: {str(e)}"
            raise # 예외 발생 시 예외 발생
    
    # PDF 번역 메인 프로세스: 텍스트 추출 -> 번역 -> PDF 생성 - 매개변수 input_pdf_path 설정 - 매개변수 output_pdf_path 설정
    def translate_pdf(self, input_pdf_path: str, output_pdf_path: str) -> None:
        """
        PDF 번역 메인 프로세스 (DevOps/IT 특화)
        
        Args:
            input_pdf_path: 입력 PDF 파일 경로
            output_pdf_path: 출력 PDF 파일 경로
        """
        try:
            # 로깅 정보 출력 = "=== DevOps/IT 특화 PDF 번역 프로세스 시작 ==="
            logger.info("=== DevOps/IT 특화 PDF 번역 프로세스 시작 ===")
            
            # 1. PDF에서 텍스트 추출 - 매개변수 input_pdf_path 설정
            extracted_text = self.extract_text_from_pdf(input_pdf_path)
            # 로깅 정보 출력 = "PDF에서 추출된 텍스트가 없습니다."
            if not extracted_text.strip():
                raise Exception("PDF에서 추출된 텍스트가 없습니다.")
            
            # 캐시 디렉토리 경로 계산 (입력 파일명 기반)
            base_name = os.path.splitext(os.path.basename(input_pdf_path))[0]
            cache_dir = os.path.join(".cache", base_name)
            combined_cache_path = os.path.join(cache_dir, "combined.txt")

            # 2. DevOps 특화 텍스트 번역
            #    - 캐시가 '완전할 때만' 재번역을 생략
            expected_chunks = len(self.split_text_into_chunks(extracted_text, Config.get_chunk_size()))
            existing_chunk_files = []
            if os.path.exists(cache_dir):
                try:
                    existing_chunk_files = [
                        f for f in os.listdir(cache_dir)
                        if f.startswith("chunk_") and f.endswith(".txt")
                    ]
                except Exception:
                    existing_chunk_files = []
            is_cache_complete = len(existing_chunk_files) == expected_chunks and os.path.exists(combined_cache_path)

            if is_cache_complete:
                logger.info(f"완전한 번역 캐시 감지({len(existing_chunk_files)}/{expected_chunks}개): 재번역 없이 PDF 생성으로 진행합니다.")
                with open(combined_cache_path, "r", encoding="utf-8") as rf:
                    translated_text = rf.read()
            else:
                if os.path.exists(combined_cache_path):
                    logger.info(f"번역 캐시 불완전({len(existing_chunk_files)}/{expected_chunks}개): 번역을 재개합니다.")
                else:
                    logger.info("번역 캐시 없음: 처음부터 번역을 시작합니다.")
                translated_text = self.translate_text(extracted_text, resume_cache_dir=cache_dir)
                # 안전하게 결합본 저장
                try:
                    os.makedirs(cache_dir, exist_ok=True)
                    with open(combined_cache_path, "w", encoding="utf-8") as cf:
                        cf.write(translated_text)
                except Exception as persist_err:
                    logger.warning(f"번역 결합본 저장 경고: {str(persist_err)}")
            
            # 3. 번역된 텍스트를 DevOps 스타일 PDF로 변환
            self.create_pdf_from_text(translated_text, output_pdf_path)
            
            # 로깅 정보 출력 = "=== DevOps/IT 특화 PDF 번역 프로세스 완료 ==="
            logger.info("=== DevOps/IT 특화 PDF 번역 프로세스 완료 ===")
            # 로깅 정보 출력 = "입력 파일: {input_pdf_path}"
            logger.info(f"입력 파일: {input_pdf_path}")
            # 로깅 정보 출력 = "출력 파일: {output_pdf_path}"
            logger.info(f"출력 파일: {output_pdf_path}")
            
        except Exception as e:
            logger.error(f"PDF 번역 프로세스 실패: {str(e)}") # 로깅 정보 출력 = "PDF 번역 프로세스 실패: {str(e)}"
            raise # 예외 발생 시 예외 발생

# 메인 함수: 파일 경로 설정 -> 입력 파일 존재 확인 -> PDF 번역 실행 - 매개변수 input_file 설정 - 매개변수 output_file 설정
def main():
    """
    메인 실행 함수
    """
    try:
        # 번역기 초기화 - 매개변수 translator 설정
        translator = PDFTranslator()  # 번역기 초기화
        
        # 파일 경로 설정 - 매개변수 input_file 설정 - 매개변수 output_file 설정
        input_file = "input.pdf"  # 입력 파일 경로
        output_file = "devops_translated_output.pdf"  # 출력 파일 경로
        
        # 입력 파일 존재 확인 - 매개변수 input_file 설정
        if not os.path.exists(input_file):
            logger.error(f"입력 파일을 찾을 수 없습니다: {input_file}")
            return
        
        # PDF 번역 실행 - 매개변수 input_file 설정 - 매개변수 output_file 설정
        translator.translate_pdf(input_file, output_file)  # PDF 번역 실행
        
        print(f"\n✅ DevOps/IT 특화 번역 완료!")  # 번역 완료 로깅
        print(f"📄 입력 파일: {input_file}")  # 입력 파일 로깅
        print(f"📄 출력 파일: {output_file}")  # 출력 파일 로깅
        print(f"🎯 초보자 친화적 번역으로 전문 용어에 대한 설명이 포함되었습니다.")  # 번역 완료 로깅
        
    # 예외 처리 - 매개변수 e 설정
    except Exception as e:
        logger.error(f"프로그램 실행 실패: {str(e)}")  # 오류 발생 로깅
        print(f"\n❌ 오류 발생: {str(e)}")  # 오류 발생 로깅
        print("LM Studio가 실행 중인지 확인해주세요.")  # LM Studio 실행 확인 로깅

# 메인 실행: 프로그램 시작 - 매개변수 __name__ 설정
if __name__ == "__main__":
    main()  # 메인 실행