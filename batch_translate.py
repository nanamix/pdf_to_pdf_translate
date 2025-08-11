#!/usr/bin/env python3
"""
배치 PDF 번역 스크립트
여러 PDF 파일을 한 번에 번역할 수 있습니다.
- 배치 번역 스크립트
- 배치 번역 스크립트 결과 출력
- 배치 번역 스크립트 결과 파일 저장
- 배치 번역 스크립트 결과 파일 로드
- 배치 번역 스크립트 결과 파일 삭제
- 배치 번역 스크립트 결과 파일 이름 변경
- 배치 번역 스크립트 결과 파일 확장자 변경
"""

import os             # 파일 시스템 작업 (파일 경로 처리)
import glob           # 파일 경로 처리 (파일 경로 처리)
from main import PDFTranslator  # PDF 번역기 클래스 (PDF 번역기 클래스)
import logging        # 로깅 (로깅 레벨, 형식 설정) - 매개변수 logging 설정
from config import load_env_file  # 설정 관리 - 매개변수 load_env_file 설정

# 로깅 설정: 로깅 레벨, 형식
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)    # 로깅 인스턴스

# 배치 번역 함수: 입력 디렉토리, 출력 디렉토리, 파일 패턴, 제외 패턴 설정 (지정된 디렉토리의 모든 PDF 파일을 배치로 번역)
def batch_translate_pdfs(input_dir: str = ".", output_dir: str = "translated", 
                        file_pattern: str = "*.pdf", exclude_patterns: list = None):    # 배치 번역 함수: 입력 디렉토리, 출력 디렉토리, 파일 패턴, 제외 패턴 설정 (지정된 디렉토리의 모든 PDF 파일을 배치로 번역)
    """
    지정된 디렉토리의 모든 PDF 파일을 배치로 번역합니다.
    
    Args:
        input_dir: 입력 PDF 파일들이 있는 디렉토리
        output_dir: 번역된 PDF 파일들을 저장할 디렉토리
        file_pattern: 파일 패턴 (예: "*.pdf", "document_*.pdf")
        exclude_patterns: 제외할 파일 패턴 리스트
    """
    
    if exclude_patterns is None:  # 제외 패턴 설정
        exclude_patterns = ["translated_*", "*_translated*"]  # 번역된 파일 제외
    
    try:
        # 번역기 초기화
        translator = PDFTranslator()  # PDF 번역기 초기화
        
        # 출력 디렉토리 생성
        if not os.path.exists(output_dir): # 출력 디렉토리 존재 확인
            os.makedirs(output_dir)  # 출력 디렉토리 생성
            logger.info(f"출력 디렉토리 생성: {output_dir}")  # 출력 디렉토리 생성 로깅
        
        # PDF 파일 찾기
        search_pattern = os.path.join(input_dir, file_pattern)  # 파일 경로 처리
        pdf_files = glob.glob(search_pattern)  # 파일 경로 처리
        
        # 제외 패턴에 맞는 파일 필터링
        filtered_files = []
        for pdf_file in pdf_files: # 파일 경로 처리
            filename = os.path.basename(pdf_file)  # 파일 이름
            should_exclude = False  # 제외 패턴 확인
            
            for pattern in exclude_patterns:  # 제외 패턴 확인
                if pattern.replace("*", "") in filename: # 제외 패턴 확인
                    should_exclude = True  # 제외 패턴 확인
                    break  # 제외 패턴 확인
            
            if not should_exclude: # 제외 패턴 확인
                filtered_files.append(pdf_file)  # 필터링된 파일 리스트에 추가
        
        if not filtered_files: # 필터링된 파일 리스트 확인
            logger.warning(f"번역할 PDF 파일을 찾을 수 없습니다: {search_pattern}")  # 번역할 PDF 파일 없음 로깅
            return  # 번역할 PDF 파일 없음 로깅
        
        logger.info(f"총 {len(filtered_files)}개의 PDF 파일을 번역합니다.")  # 번역할 PDF 파일 수 로깅
        
        # 배치 번역 실행
        success_count = 0  # 성공 파일 수
        failed_files = []  # 실패 파일 리스트
        
        for i, pdf_file in enumerate(filtered_files, 1):  # 배치 번역 실행
            try:
                filename = os.path.basename(pdf_file)  # 파일 이름
                name_without_ext = os.path.splitext(filename)[0]  # 파일 이름 확장자 제거
                output_file = os.path.join(output_dir, f"translated_{name_without_ext}.pdf")  # 출력 파일 경로
                
                logger.info(f"[{i}/{len(filtered_files)}] 번역 중: {filename}")  # 번역 중 로깅
                
                # PDF 번역 실행
                translator.translate_pdf(pdf_file, output_file)
                
                success_count += 1  # 성공 파일 수 증가
                logger.info(f"✅ 번역 완료: {filename} → {os.path.basename(output_file)}")  # 번역 완료 로깅
                
            except Exception as e: # 예외 처리
                logger.error(f"❌ 번역 실패: {filename} - {str(e)}")  # 번역 실패 로깅
                failed_files.append((pdf_file, str(e)))  # 실패 파일 리스트에 추가
        
        # 결과 요약 (배치 번역 결과 요약)
        print("\n" + "=" * 60)  # 배치 번역 결과 요약
        print("📊 배치 번역 결과 요약")  # 배치 번역 결과 요약
        print("=" * 60)  # 배치 번역 결과 요약
        print(f"📁 입력 디렉토리: {input_dir}")  # 배치 번역 결과 요약
        print(f"📁 출력 디렉토리: {output_dir}")  # 배치 번역 결과 요약
        print(f"📄 총 파일 수: {len(filtered_files)}")  # 배치 번역 결과 요약
        print(f"✅ 성공: {success_count}")  # 배치 번역 결과 요약
        print(f"❌ 실패: {len(failed_files)}")  # 배치 번역 결과 요약
        
        if failed_files: # 실패 파일 리스트 확인
            print("\n❌ 실패한 파일들:")  # 배치 번역 결과 요약
            for file_path, error in failed_files:  # 실패 파일 리스트 출력
                print(f"   - {os.path.basename(file_path)}: {error}")  # 실패 파일 리스트 출력
        
        print("=" * 60)  # 배치 번역 결과 요약
        
    except Exception as e: # 예외 처리
        logger.error(f"배치 번역 프로세스 실패: {str(e)}")  # 배치 번역 프로세스 실패 로깅
        raise  # 예외 발생 시 예외 발생

# 메인 실행 함수: 사용자 입력 받기 -> 배치 번역 실행 -> 결과 요약
def main():
    """
    메인 실행 함수
    """ # 메인 실행 함수: 사용자 입력 받기 -> 배치 번역 실행 -> 결과 요약
    print("🚀 배치 PDF 번역 도구")  # 배치 PDF 번역 도구 시작
    print("=" * 50)  # 배치 PDF 번역 도구 시작
    
    # 사용자 입력 받기 (입력 디렉토리, 출력 디렉토리, 파일 패턴)
    input_dir = input("📁 입력 디렉토리 (기본값: 현재 디렉토리): ").strip() or "."  # 입력 디렉토리 설정
    output_dir = input("📁 출력 디렉토리 (기본값: 'translated'): ").strip() or "translated"  # 출력 디렉토리 설정
    file_pattern = input("📄 파일 패턴 (기본값: '*.pdf'): ").strip() or "*.pdf"  # 파일 패턴 설정
    
    print(f"\n📋 설정 정보:")  # 설정 정보 출력
    print(f"   입력 디렉토리: {input_dir}")  # 설정 정보 출력
    print(f"   출력 디렉토리: {output_dir}")  # 설정 정보 출력
    print(f"   파일 패턴: {file_pattern}")  # 설정 정보 출력
    
    confirm = input("\n계속하시겠습니까? (y/N): ").strip().lower()  # 계속 진행 여부 확인
    
    if confirm in ['y', 'yes', '예']:  # 계속 진행 여부 확인
        try:
            batch_translate_pdfs(input_dir, output_dir, file_pattern)  # 배치 번역 실행
        except Exception as e: # 예외 처리
            print(f"\n❌ 오류 발생: {str(e)}")  # 오류 발생 로깅
    else: # 계속 진행 여부 확인
        print("❌ 작업이 취소되었습니다.")  # 작업 취소 로깅

# 메인 실행: 프로그램 시작
if __name__ == "__main__":
    main() # 메인 실행
