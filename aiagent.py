import os
from pypdf import PdfReader
import google.generativeai as genai

# Gemini 설정
genai.configure(api_key=os.environ["GEMINI_API_KEY"])
model = genai.GenerativeModel("models/gemini-2.5-flash")


def extract_text_from_pdf(pdf_path: str) -> str:
    reader = PdfReader(pdf_path)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    return text.strip()


def review_pdf(pdf_path: str) -> str:
    text = extract_text_from_pdf(pdf_path)

    if not text:
        return "PDF에서 텍스트를 추출하지 못했습니다."

    text = text[:12000]

    prompt = f"""
            너는 컴퓨터공학과 대학 교수다.
            아래 학생 보고서를 읽고 **냉정하지만 건설적으로** 평가하라.

            [평가 기준]
            1. 문제 정의의 명확성 (10점)
            2. 논리적 구조와 흐름 (10점)
            3. 기술적/학문적 정확성 (10점)
            4. 표현력 및 가독성 (10점)

            [출력 형식]
            - 항목별 점수 (각 10점 만점)
            - 잘한 점
            - 개선이 필요한 점
            - 총평 (교수 피드백 톤)

            [보고서 내용]
            {text}
            """

    print("Gemini에게 리뷰 요청")
    response = model.generate_content(prompt)
    print("Gemini 응답 수신 완료")
    return response.text

if __name__ == "__main__":
    pdf_path = input("리뷰할 PDF 경로를 입력하세요: ").strip()
    print("입력된 경로:", repr(pdf_path))

    # 따옴표 제거
    if (
        (pdf_path.startswith("'") and pdf_path.endswith("'")) or
        (pdf_path.startswith('"') and pdf_path.endswith('"'))
    ):
        pdf_path = pdf_path[1:-1]

    # 사용자 홈, 공백 정리
    pdf_path = os.path.expanduser(pdf_path)
    pdf_path = pdf_path.replace("/ ", "/")

    print("정규화된 경로:", repr(pdf_path))
    print("파일 존재 여부:", os.path.exists(pdf_path))

    if not os.path.exists(pdf_path):
        print("이 경로에 파일이 실제로 없습니다.")
        exit(1)

    result = review_pdf(pdf_path)
    print("\n===== AI 리뷰 결과 =====\n")
    print(result)

