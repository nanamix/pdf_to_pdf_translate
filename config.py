#!/usr/bin/env python3
"""
DevOps/IT PDF 번역 도구 설정 파일
"""

import os # 파일 시스템 작업 - 매개변수 os 설정
from typing import Optional # 타입 힌트 - 매개변수 Optional 설정

# 애플리케이션 설정 관리 클래스 - 매개변수 Config 설정
class Config:
    """
    애플리케이션 설정 관리 클래스
    """
    
    # LM Studio API 설정
    DEFAULT_LM_STUDIO_URL = "http://localhost:1234/v1/chat/completions"
    
    # 번역 설정
    DEFAULT_TEMPERATURE = 0.2 # 번역 온도 - 매개변수 DEFAULT_TEMPERATURE 설정
    DEFAULT_MAX_TOKENS = 4000 # 최대 토큰 수 - 매개변수 DEFAULT_MAX_TOKENS 설정
    DEFAULT_TIMEOUT = 300 # 타임아웃 - 매개변수 DEFAULT_TIMEOUT 설정
    DEFAULT_CHUNK_SIZE = 3000 # 청크 크기 - 매개변수 DEFAULT_CHUNK_SIZE 설정
    DEFAULT_CHUNK_SLEEP_MS = 500 # 청크 간 휴지시간(ms)
    DEFAULT_COOLDOWN_EVERY = 30  # N개 청크마다 쿨다운
    DEFAULT_COOLDOWN_SECONDS = 30 # 쿨다운 시간(초)
    DEFAULT_MAX_CHUNKS_PER_RUN = 0 # 0이면 제한 없음
    
    # PDF 설정
    DEFAULT_PAGE_SIZE = "A4" # 페이지 크기 - 매개변수 DEFAULT_PAGE_SIZE 설정
    DEFAULT_FONT_SIZE = 11 # 폰트 크기 - 매개변수 DEFAULT_FONT_SIZE 설정
    DEFAULT_LEADING = 16 # 줄 간격 - 매개변수 DEFAULT_LEADING 설정
    DEFAULT_FONT_PATH = "" # 사용자 지정 폰트 경로(선택)
    
    @classmethod # 클래스 메서드 설정 - 매개변수 cls 설정
    def get_lm_studio_url(cls) -> str:
        """
        LM Studio API URL을 반환합니다.
        환경 변수 LM_STUDIO_URL이 설정되어 있으면 해당 값을 사용하고,
        없으면 기본값을 사용합니다.
        
        Returns:
            LM Studio API URL
        """
        return os.getenv("LM_STUDIO_URL", cls.DEFAULT_LM_STUDIO_URL) # LM Studio API URL 반환 - 매개변수 cls 설정
    
    @classmethod # 클래스 메서드 설정 - 매개변수 cls 설정
    def get_temperature(cls) -> float:
        """
        번역 temperature 값을 반환합니다.
        
        Returns:
            temperature 값
        """
        temp_str = os.getenv("TRANSLATION_TEMPERATURE") # 환경 변수 TRANSLATION_TEMPERATURE 반환 - 매개변수 temp_str 설정
        if temp_str:
            try:
                return float(temp_str) # 번역 온도 반환 - 매개변수 temp_str 설정
            except ValueError:
                pass
        return cls.DEFAULT_TEMPERATURE # 기본 번역 온도 반환 - 매개변수 cls 설정
    
    @classmethod # 클래스 메서드 설정 - 매개변수 cls 설정
    def get_max_tokens(cls) -> int: # 최대 토큰 수 반환 함수 - 매개변수 cls 설정
        """
        최대 토큰 수를 반환합니다.
        
        Returns:
            최대 토큰 수
        """
        tokens_str = os.getenv("MAX_TOKENS") # 환경 변수 MAX_TOKENS 반환 - 매개변수 tokens_str 설정
        if tokens_str:
            try:
                return int(tokens_str) # 최대 토큰 수 반환 - 매개변수 tokens_str 설정
            except ValueError:
                pass
        return cls.DEFAULT_MAX_TOKENS # 기본 최대 토큰 수 반환 - 매개변수 cls 설정
    
    @classmethod # 클래스 메서드 설정 - 매개변수 cls 설정
    def get_timeout(cls) -> int: # 타임아웃 반환 함수 - 매개변수 cls 설정
        """
        API 요청 타임아웃을 반환합니다.
        
        Returns:
            타임아웃 (초)
        """
        timeout_str = os.getenv("API_TIMEOUT") # 환경 변수 API_TIMEOUT 반환 - 매개변수 timeout_str 설정
        if timeout_str:
            try:
                return int(timeout_str) # 타임아웃 반환 - 매개변수 timeout_str 설정
            except ValueError:
                pass
        return cls.DEFAULT_TIMEOUT # 기본 타임아웃 반환 - 매개변수 cls 설정
    
    @classmethod # 클래스 메서드 설정 - 매개변수 cls 설정
    def get_chunk_size(cls) -> int: # 청크 크기 반환 함수 - 매개변수 cls 설정
        """
        텍스트 청크 크기를 반환합니다.
        
        Returns:
            청크 크기 (문자 수)
        """
        chunk_size_str = os.getenv("CHUNK_SIZE") # 환경 변수 CHUNK_SIZE 반환 - 매개변수 chunk_size_str 설정
        if chunk_size_str:
            try:
                return int(chunk_size_str) # 청크 크기 반환 - 매개변수 chunk_size_str 설정
            except ValueError:
                pass
        return cls.DEFAULT_CHUNK_SIZE # 기본 청크 크기 반환 - 매개변수 cls 설정

    @classmethod
    def get_chunk_sleep_ms(cls) -> int:
        sleep_ms_str = os.getenv("CHUNK_SLEEP_MS")
        if sleep_ms_str:
            try:
                return int(sleep_ms_str)
            except ValueError:
                pass
        return cls.DEFAULT_CHUNK_SLEEP_MS

    @classmethod
    def get_cooldown_every(cls) -> int:
        every_str = os.getenv("COOLDOWN_EVERY")
        if every_str:
            try:
                return int(every_str)
            except ValueError:
                pass
        return cls.DEFAULT_COOLDOWN_EVERY

    @classmethod
    def get_cooldown_seconds(cls) -> int:
        seconds_str = os.getenv("COOLDOWN_SECONDS")
        if seconds_str:
            try:
                return int(seconds_str)
            except ValueError:
                pass
        return cls.DEFAULT_COOLDOWN_SECONDS

    @classmethod
    def get_max_chunks_per_run(cls) -> int:
        limit_str = os.getenv("MAX_CHUNKS_PER_RUN")
        if limit_str:
            try:
                return int(limit_str)
            except ValueError:
                pass
        return cls.DEFAULT_MAX_CHUNKS_PER_RUN
    
    @classmethod # 클래스 메서드 설정 - 매개변수 cls 설정
    def get_page_size(cls) -> str: # PDF 페이지 크기 반환 함수 - 매개변수 cls 설정
        """
        PDF 페이지 크기를 반환합니다.
        
        Returns:
            페이지 크기
        """
        return os.getenv("PDF_PAGE_SIZE", cls.DEFAULT_PAGE_SIZE) # PDF 페이지 크기 반환 - 매개변수 cls 설정
    
    @classmethod # 클래스 메서드 설정 - 매개변수 cls 설정
    def get_font_size(cls) -> int: # 폰트 크기 반환 함수 - 매개변수 cls 설정
        """
        PDF 폰트 크기를 반환합니다.
        
        Returns:
            폰트 크기
        """
        font_size_str = os.getenv("PDF_FONT_SIZE") # 환경 변수 PDF_FONT_SIZE 반환 - 매개변수 font_size_str 설정
        if font_size_str: # 폰트 크기 문자열이 있으면
            try:
                return int(font_size_str) # 폰트 크기 반환 - 매개변수 font_size_str 설정
            except ValueError:
                pass
        return cls.DEFAULT_FONT_SIZE # 기본 폰트 크기 반환 - 매개변수 cls 설정
    
    @classmethod # 클래스 메서드 설정 - 매개변수 cls 설정
    def get_leading(cls) -> int: # PDF 줄 간격 반환 함수 - 매개변수 cls 설정
        """
        PDF 줄 간격을 반환합니다.
        
        Returns:
            줄 간격
        """
        leading_str = os.getenv("PDF_LEADING") # 환경 변수 PDF_LEADING 반환 - 매개변수 leading_str 설정
        if leading_str:
            try:
                return int(leading_str) # 줄 간격 반환 - 매개변수 leading_str 설정
            except ValueError:
                pass
        return cls.DEFAULT_LEADING # 기본 줄 간격 반환 - 매개변수 cls 설정

    @classmethod
    def get_font_path(cls) -> str:
        """
        사용자 지정 TTF/OTF 폰트 경로를 반환합니다. (옵션)
        """
        return os.getenv("PDF_FONT_PATH", cls.DEFAULT_FONT_PATH)
    
    @classmethod # 클래스 메서드 설정 - 매개변수 cls 설정
    def print_current_config(cls): # 현재 설정 출력 함수 - 매개변수 cls 설정
        """
        현재 설정을 출력합니다.
        """
        print("=" * 50) # 설정 출력
        print("🔧 현재 설정") # 설정 출력
        print("=" * 50) # 설정 출력
        print(f"📡 LM Studio URL: {cls.get_lm_studio_url()}") # LM Studio URL 출력
        print(f"🌡️  Temperature: {cls.get_temperature()}") # 번역 온도 출력
        print(f"🔢 Max Tokens: {cls.get_max_tokens()}") # 최대 토큰 수 출력
        print(f"⏱️  Timeout: {cls.get_timeout()}초") # 타임아웃 출력
        print(f"📦 Chunk Size: {cls.get_chunk_size()} 문자") # 청크 크기 출력
        print(f"⏳ Chunk Sleep: {cls.get_chunk_sleep_ms()} ms")
        print(f"🧊 Cooldown Every: {cls.get_cooldown_every()} 청크마다 {cls.get_cooldown_seconds()}초 쿨다운")
        print(f"🔁 Max Chunks/Run: {cls.get_max_chunks_per_run()} (0은 제한 없음)")
        print(f"📄 Page Size: {cls.get_page_size()}") # 페이지 크기 출력
        print(f"📝 Font Size: {cls.get_font_size()}") # 폰트 크기 출력
        print(f"📏 Leading: {cls.get_leading()}") # 줄 간격 출력
        print(f"🔤 Font Path: {cls.get_font_path() or '(미지정)'}")
        print("=" * 50) # 설정 출력
    
    @classmethod # 클래스 메서드 설정 - 매개변수 cls 설정
    def create_env_template(cls, filename: str = ".env.template"): # 환경 변수 템플릿 파일 생성 함수 - 매개변수 cls 설정 - 매개변수 filename 설정
        """
        환경 변수 템플릿 파일을 생성합니다.
        
        Args:
            filename: 템플릿 파일명
        """
        template_content = f"""# DevOps/IT PDF 번역 도구 환경 변수 설정
# 이 파일을 .env로 복사하고 값을 수정하세요

# LM Studio API 설정
LM_STUDIO_URL={cls.DEFAULT_LM_STUDIO_URL}

# 번역 설정
TRANSLATION_TEMPERATURE={cls.DEFAULT_TEMPERATURE}
MAX_TOKENS={cls.DEFAULT_MAX_TOKENS}
API_TIMEOUT={cls.DEFAULT_TIMEOUT}
CHUNK_SIZE={cls.DEFAULT_CHUNK_SIZE}
CHUNK_SLEEP_MS={cls.DEFAULT_CHUNK_SLEEP_MS}
COOLDOWN_EVERY={cls.DEFAULT_COOLDOWN_EVERY}
COOLDOWN_SECONDS={cls.DEFAULT_COOLDOWN_SECONDS}
MAX_CHUNKS_PER_RUN={cls.DEFAULT_MAX_CHUNKS_PER_RUN}

# PDF 설정
PDF_PAGE_SIZE={cls.DEFAULT_PAGE_SIZE}
PDF_FONT_SIZE={cls.DEFAULT_FONT_SIZE}
PDF_LEADING={cls.DEFAULT_LEADING}
PDF_FONT_PATH=
"""
        
        with open(filename, 'w', encoding='utf-8') as f: # 환경 변수 파일 열기
            f.write(template_content) # 환경 변수 파일 쓰기
        
        print(f"✅ 환경 변수 템플릿 파일이 생성되었습니다: {filename}") # 환경 변수 파일 생성 완료 로깅
        print("💡 이 파일을 .env로 복사하고 값을 수정하세요.") # 환경 변수 파일 생성 안내 메시지

def load_env_file(env_file: str = ".env"): # 환경 변수 파일 로드 함수 - 매개변수 env_file 설정
    """
    .env 파일을 로드합니다.
    
    Args:
        env_file: 환경 변수 파일 경로
    """
    if os.path.exists(env_file): # 환경 변수 파일 존재 확인
        with open(env_file, 'r', encoding='utf-8') as f: # 환경 변수 파일 열기
            for line in f: # 환경 변수 파일 읽기
                line = line.strip() # 환경 변수 줄 정리
                if line and not line.startswith('#') and '=' in line: # 환경 변수 파일 로드
                    key, value = line.split('=', 1) # 환경 변수 분리
                    os.environ[key.strip()] = value.strip() # 환경 변수 설정
        print(f"✅ 환경 변수 파일을 로드했습니다: {env_file}") # 환경 변수 파일 로드 완료 로깅

# 메인 함수 - 매개변수 __name__ 설정
if __name__ == "__main__":
    # 환경 변수 파일 로드
    load_env_file() # 환경 변수 파일 로드
    
    # 현재 설정 출력
    Config.print_current_config() # 현재 설정 출력
    
    # 템플릿 파일 생성
    Config.create_env_template() # 템플릿 파일 생성
