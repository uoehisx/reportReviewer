# PDF Report Reviewer AI Agent
본 프로젝트는 사용자가 작성한 보고서 PDF를 입력으로 받아, 해당 문서를 분석&피드백하는 AI 기반 보고서 리뷰 에이전트를 직접 설계, 구현한 프로젝트이다.
**단순히 범용 AI 도구**에 문서를 입력하는 방식이 아니라, PDF처리,텍스트 추출, 평가 기준이 구조화된 프롬프트, Gemini API 호출까지의 전체 파이프라인을 하나의 AI Agent로 구현하였다. 

# 개발 배경
본 프로젝트는 졸업프로젝트 중간 점검 과정에서 보고서 품질 개선을 목적으로 활용되었다.

## System Overview

프로젝트는 다음과 같은 흐름으로 동작한다.

1. 사용자가 리뷰할 PDF 파일 경로를 입력
2. 입력 경로 정규화 및 파일 존재 여부 검증
3. `pypdf` 라이브러리를 이용한 PDF 텍스트 추출
4. Gemini API에 평가 프롬프트와 함께 텍스트 전달
5. 교수 시점의 평가 결과(점수 + 피드백) 출력

PDF 내부 구조 문제로 텍스트 추출이 불가능한 경우,  
AI 에이전트는 해당 상황을 감지하고 제한적인 평가 결과를 반환하도록 설계되었다.

## Project Structure

aiagent/
├── aiagent.py # 메인 실행 파일 (PDF 입력 및 리뷰 실행)
├── gemini_test.py # Gemini API 연결 테스트
├── pyproject.toml # uv 기반 프로젝트 설정 파일
├── .venv/ # Python 가상환경 (uv 관리)
└── README.md

## Setup & Installation

### 1. Clone Repository
```bash
git clone <repository-url>
cd aiagent
```
2. Create Virtual Environment
```bash
uv venv --python /opt/homebrew/bin/python3.12
source .venv/bin/activate
```
3. Install Dependencies
```bash
uv add google-generativeai pypdf httpx requests beautifulsoup4
```
4. Set Gemini API Key
```bash
export GEMINI_API_KEY="YOUR_API_KEY"
```
5. Usage
```bash
python aiagent.py
```
6. 실행 후 리뷰할 PDF 파일의 절대 경로 또는 상대 경로를 입력한다.

- 참고:
macOS 보안 정책으로 인해
Downloads 폴더의 파일은 권한 문제가 발생할 수 있으므로
프로젝트 디렉터리로 파일을 이동한 뒤 실행하는 것을 권장한다.