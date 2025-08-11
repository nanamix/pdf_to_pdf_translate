#!/usr/bin/env python3
"""
DevOps/IT PDF 번역 도구 설정 파일
"""

import os
from typing import Optional

class Config:
    """
    애플리케이션 설정 관리 클래스
    """
    
    # LM Studio API 설정
    DEFAULT_LM_STUDIO_URL = "http://localhost:1234/v1/chat/completions"
    
    # 번역 설정
    DEFAULT_TEMPERATURE = 0.2
    DEFAULT_MAX_TOKENS = 4000
    DEFAULT_TIMEOUT = 300
    DEFAULT_CHUNK_SIZE = 3000
    
    # PDF 설정
    DEFAULT_PAGE_SIZE = "A4"
    DEFAULT_FONT_SIZE = 11
    DEFAULT_LEADING = 16
    
    @classmethod
    def get_lm_studio_url(cls) -> str:
        """
        LM Studio API URL을 반환합니다.
        환경 변수 LM_STUDIO_URL이 설정되어 있으면 해당 값을 사용하고,
        없으면 기본값을 사용합니다.
        
        Returns:
            LM Studio API URL
        """
        return os.getenv("LM_STUDIO_URL", cls.DEFAULT_LM_STUDIO_URL)
    
    @classmethod
    def get_temperature(cls) -> float:
        """
        번역 temperature 값을 반환합니다.
        
        Returns:
            temperature 값
        """
        temp_str = os.getenv("TRANSLATION_TEMPERATURE")
        if temp_str:
            try:
                return float(temp_str)
            except ValueError:
                pass
        return cls.DEFAULT_TEMPERATURE
    
    @classmethod
    def get_max_tokens(cls) -> int:
        """
        최대 토큰 수를 반환합니다.
        
        Returns:
            최대 토큰 수
        """
        tokens_str = os.getenv("MAX_TOKENS")
        if tokens_str:
            try:
                return int(tokens_str)
            except ValueError:
                pass
        return cls.DEFAULT_MAX_TOKENS
    
    @classmethod
    def get_timeout(cls) -> int:
        """
        API 요청 타임아웃을 반환합니다.
        
        Returns:
            타임아웃 (초)
        """
        timeout_str = os.getenv("API_TIMEOUT")
        if timeout_str:
            try:
                return int(timeout_str)
            except ValueError:
                pass
        return cls.DEFAULT_TIMEOUT
    
    @classmethod
    def get_chunk_size(cls) -> int:
        """
        텍스트 청크 크기를 반환합니다.
        
        Returns:
            청크 크기 (문자 수)
        """
        chunk_size_str = os.getenv("CHUNK_SIZE")
        if chunk_size_str:
            try:
                return int(chunk_size_str)
            except ValueError:
                pass
        return cls.DEFAULT_CHUNK_SIZE
    
    @classmethod
    def get_page_size(cls) -> str:
        """
        PDF 페이지 크기를 반환합니다.
        
        Returns:
            페이지 크기
        """
        return os.getenv("PDF_PAGE_SIZE", cls.DEFAULT_PAGE_SIZE)
    
    @classmethod
    def get_font_size(cls) -> int:
        """
        PDF 폰트 크기를 반환합니다.
        
        Returns:
            폰트 크기
        """
        font_size_str = os.getenv("PDF_FONT_SIZE")
        if font_size_str:
            try:
                return int(font_size_str)
            except ValueError:
                pass
        return cls.DEFAULT_FONT_SIZE
    
    @classmethod
    def get_leading(cls) -> int:
        """
        PDF 줄 간격을 반환합니다.
        
        Returns:
            줄 간격
        """
        leading_str = os.getenv("PDF_LEADING")
        if leading_str:
            try:
                return int(leading_str)
            except ValueError:
                pass
        return cls.DEFAULT_LEADING
    
    @classmethod
    def print_current_config(cls):
        """
        현재 설정을 출력합니다.
        """
        print("=" * 50)
        print("🔧 현재 설정")
        print("=" * 50)
        print(f"📡 LM Studio URL: {cls.get_lm_studio_url()}")
        print(f"🌡️  Temperature: {cls.get_temperature()}")
        print(f"🔢 Max Tokens: {cls.get_max_tokens()}")
        print(f"⏱️  Timeout: {cls.get_timeout()}초")
        print(f"📦 Chunk Size: {cls.get_chunk_size()} 문자")
        print(f"📄 Page Size: {cls.get_page_size()}")
        print(f"📝 Font Size: {cls.get_font_size()}")
        print(f"📏 Leading: {cls.get_leading()}")
        print("=" * 50)
    
    @classmethod
    def create_env_template(cls, filename: str = ".env.template"):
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

# PDF 설정
PDF_PAGE_SIZE={cls.DEFAULT_PAGE_SIZE}
PDF_FONT_SIZE={cls.DEFAULT_FONT_SIZE}
PDF_LEADING={cls.DEFAULT_LEADING}
"""
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(template_content)
        
        print(f"✅ 환경 변수 템플릿 파일이 생성되었습니다: {filename}")
        print("💡 이 파일을 .env로 복사하고 값을 수정하세요.")

def load_env_file(env_file: str = ".env"):
    """
    .env 파일을 로드합니다.
    
    Args:
        env_file: 환경 변수 파일 경로
    """
    if os.path.exists(env_file):
        with open(env_file, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    os.environ[key.strip()] = value.strip()
        print(f"✅ 환경 변수 파일을 로드했습니다: {env_file}")

if __name__ == "__main__":
    # 환경 변수 파일 로드
    load_env_file()
    
    # 현재 설정 출력
    Config.print_current_config()
    
    # 템플릿 파일 생성
    Config.create_env_template()
