import pdfplumber   # pdf 파일 읽기 (pdf 파일 읽기 / 텍스트 추출)
import requests     # 네트워크 요청 (LM Studio API 호출)
import json         # 데이터 구조 변환 (JSON 형식 사용)
import logging      # 로깅 (로깅 레벨, 형식 설정)
from reportlab.lib.pagesizes import letter, A4  # 페이지 크기 (A4 사용)
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer  # PDF 생성 (한글 폰트 사용)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle  # 스타일 (한글 폰트 사용)
from reportlab.pdfbase import pdfmetrics  # 폰트 (한글 폰트 사용)
from reportlab.pdfbase.ttfonts import TTFont  # 폰트 (한글 폰트 사용)
import os  # 파일 시스템 작업
from typing import Optional  # 타입 힌트

# 로깅 설정: 로깅 레벨, 형식
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)    # 로깅 인스턴스

class PDFTranslator:
    """
    PDF 번역기 클래스
    
    Attributes:
        lm_studio_url: LM Studio API 엔드포인트 URL
    """
    # 초기화 (LM Studio API 엔드포인트 URL 설정)
    def __init__(self, lm_studio_url: str = "http://localhost:1234/v1/chat/completions"):
        """
        PDF 번역기 초기화
        
        Args:
            lm_studio_url: LM Studio API 엔드포인트 URL
        """
        self.lm_studio_url = lm_studio_url  # LM Studio API 엔드포인트 URL 설정
        self.headers = {
            "Content-Type": "application/json"  # 헤더 설정
        }
        
    # PDF 텍스트 추출: pdfplumber 사용(pdf 파일 읽기 / 텍스트 추출)
    def extract_text_from_pdf(self, pdf_path: str) -> str:
        """
        PDF에서 텍스트 추출
        
        Args:
            pdf_path: PDF 파일 경로
            
        Returns:
            추출된 텍스트
        """
        try:
            logger.info(f"PDF 텍스트 추출 시작: {pdf_path}")
            text = ""  # 텍스트 초기화
            
            with pdfplumber.open(pdf_path) as pdf:  # PDF 파일 열기
                for page_num, page in enumerate(pdf.pages, 1):  # 페이지 번호 처리
                    logger.info(f"페이지 {page_num} 처리 중...")  # 페이지 번호 처리 로깅
                    page_text = page.extract_text()  # 페이지 텍스트 추출
                    if page_text:
                        text += page_text + "\n\n"  # 텍스트 추가
            
            logger.info(f"텍스트 추출 완료. 총 {len(text)} 문자")  # 텍스트 추출 완료 로깅
            return text.strip()  # 텍스트 반환
            
        except Exception as e:
            logger.error(f"PDF 텍스트 추출 실패: {str(e)}")  # 텍스트 추출 실패 로깅
            raise  # 예외 발생 시 예외 발생
    
    # 텍스트 번역: LM Studio API 사용 + 프롬프트 구성 + 번역 옵션 설정 (LM Studio API 사용 + 프롬프트 구성 + 번역 옵션 설정)
    def translate_text(self, text: str, source_lang: str = "English", target_lang: str = "Korean") -> str:
        """
        LM Studio를 사용하여 텍스트 번역
        
        Args:
            text: 번역할 텍스트
            source_lang: 원본 언어
            target_lang: 대상 언어
            
        Returns:
            번역된 텍스트
        """
        try:
            logger.info("번역 시작...")  # 번역 시작 로깅
            
            # 번역 프롬프트 구성
            prompt = f"""다음 {source_lang} 텍스트를 {target_lang}로 번역해주세요. 
번역 시 다음 사항을 지켜주세요:
1. 원문의 의미를 정확히 전달
2. 자연스러운 {target_lang} 표현 사용
3. 문단 구조 유지
4. 전문 용어가 있다면 적절한 {target_lang} 용어 사용

원문:
{text}

번역:"""

            payload = {
                "messages": [
                    {
                        "role": "user",  # 역할 설정
                        "content": prompt  # 프롬프트 설정
                    }
                ],
                "temperature": 0.3,  # 온도 설정
                "max_tokens": 4000,  # 최대 토큰 수 설정
                "stream": False  # 스트리밍 설정
            }
            
            logger.info("LM Studio API 호출 중...")  # LM Studio API 호출 중 로깅
            response = requests.post(self.lm_studio_url, headers=self.headers, json=payload, timeout=300)  # LM Studio API 호출
            
            if response.status_code == 200:
                result = response.json()  # 응답 데이터 처리
                translated_text = result['choices'][0]['message']['content']  # 번역된 텍스트 추출
                logger.info("번역 완료")  # 번역 완료 로깅
                return translated_text
            else:
                logger.error(f"API 호출 실패: {response.status_code} - {response.text}")  # API 호출 실패 로깅
                raise Exception(f"번역 API 호출 실패: {response.status_code}")  # 번역 API 호출 실패 로깅
                
        except requests.exceptions.ConnectionError:
            logger.error("LM Studio에 연결할 수 없습니다. LM Studio가 실행 중인지 확인해주세요.")  # LM Studio 연결 실패 로깅
            raise  # 예외 발생 시 예외 발생
        except Exception as e:
            logger.error(f"번역 실패: {str(e)}")  # 번역 실패 로깅
            raise
    
    # 텍스트를 PDF로 변환: reportlab 사용(PDF 생성 / 텍스트 추가)
    def create_pdf_from_text(self, text: str, output_path: str) -> None:
        """
        번역된 텍스트를 PDF로 변환
        
        Args:
            text: PDF로 변환할 텍스트
            output_path: 출력 PDF 파일 경로
        """
        try:
            logger.info(f"PDF 생성 시작: {output_path}")  # PDF 생성 시작 로깅
            
            # PDF 문서 생성
            doc = SimpleDocTemplate(output_path, pagesize=A4)  # PDF 문서 생성
            story = []  # 스토리 초기화
            
            # 스타일 설정
            styles = getSampleStyleSheet()  # 스타일 설정
            
            # 한글 폰트 설정 (기본 폰트 사용)
            normal_style = ParagraphStyle(
                'Normal',  # 스타일 이름
                parent=styles['Normal'],  # 스타일 부모
                fontSize=12,  # 폰트 크기
                leading=18,  # 줄 간격
                spaceAfter=12  # 문단 간격
            )
            
            # 텍스트를 문단으로 분할
            paragraphs = text.split('\n\n')  # 텍스트를 문단으로 분할
            
            for paragraph in paragraphs:  # 문단 처리
                if paragraph.strip():
                    # 문단 생성
                    p = Paragraph(paragraph.strip(), normal_style)  # 문단 생성
                    story.append(p)  # 스토리에 문단 추가
                    story.append(Spacer(1, 6))  # 스페이서 추가
            
            # PDF 빌드
            doc.build(story)  # PDF 빌드
            logger.info("PDF 생성 완료")  # PDF 생성 완료 로깅
            
        except Exception as e:
            logger.error(f"PDF 생성 실패: {str(e)}")  # PDF 생성 실패 로깅
            raise
    
    # PDF 번역 메인 프로세스: 텍스트 추출 -> 번역 -> PDF 생성
    def translate_pdf(self, input_pdf_path: str, output_pdf_path: str) -> None:
        """
        PDF 번역 메인 프로세스
        
        Args:
            input_pdf_path: 입력 PDF 파일 경로
            output_pdf_path: 출력 PDF 파일 경로
        """
        try:
            logger.info("=== PDF 번역 프로세스 시작 ===")
            
            # 1. PDF에서 텍스트 추출
            extracted_text = self.extract_text_from_pdf(input_pdf_path)
            
            if not extracted_text.strip():
                raise Exception("PDF에서 추출된 텍스트가 없습니다.")
            
            # 2. 텍스트 번역
            translated_text = self.translate_text(extracted_text)  # 텍스트 번역
            
            # 3. 번역된 텍스트를 PDF로 변환
            self.create_pdf_from_text(translated_text, output_pdf_path)  # 번역된 텍스트를 PDF로 변환
            
            logger.info("=== PDF 번역 프로세스 완료 ===")
            logger.info(f"입력 파일: {input_pdf_path}")  # 입력 파일 로깅
            logger.info(f"출력 파일: {output_pdf_path}")  # 출력 파일 로깅
            
        except Exception as e:
            logger.error(f"PDF 번역 프로세스 실패: {str(e)}")  # PDF 번역 프로세스 실패 로깅
            raise  # 예외 발생 시 예외 발생

# 메인 함수: 파일 경로 설정 -> 입력 파일 존재 확인 -> PDF 번역 실행
def main():
    """
    메인 실행 함수
    """
    try:
        # 번역기 초기화
        translator = PDFTranslator()  # 번역기 초기화
        
        # 파일 경로 설정
        input_file = "input.pdf"  # 입력 파일 경로
        output_file = "translated_output.pdf"  # 출력 파일 경로
        
        # 입력 파일 존재 확인
        if not os.path.exists(input_file):
            logger.error(f"입력 파일을 찾을 수 없습니다: {input_file}")
            return
        
        # PDF 번역 실행
        translator.translate_pdf(input_file, output_file)  # PDF 번역 실행
        
        print(f"\n✅ 번역 완료!")  # 번역 완료 로깅
        print(f"📄 입력 파일: {input_file}")  # 입력 파일 로깅
        print(f"📄 출력 파일: {output_file}")  # 출력 파일 로깅
        
    except Exception as e:
        logger.error(f"프로그램 실행 실패: {str(e)}")
        print(f"\n❌ 오류 발생: {str(e)}")  # 오류 발생 로깅
        print("LM Studio가 실행 중인지 확인해주세요.")  # LM Studio 실행 확인 로깅

# 메인 실행: 프로그램 시작
if __name__ == "__main__":
    main()  # 메인 실행