import os
from openai import OpenAI
from dotenv import load_dotenv


def main():
    load_dotenv()

    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    code = """def load_numbers(path):
    f = open(path, "r")
    data = f.readlines()
    f.close()
    nums = []
    for x in data:
        nums.append(int(x.strip()))
    return nums

def average(nums):
    s = 0
    for n in nums:
        s += n
    return s / len(nums)

file_path = "numbers.txt"
numbers = load_numbers(file_path)
print("Average:", average(numbers))"""

    programming_language = "Python"
    score_scale = "1 to 10"

    prompt = f"""
    <instruction>
    You are an expert programming code reviewer. Your task is to evaluate the quality of the provided code snippet.
    Code is written in {programming_language}.
    
    Please provide a score on a scale from {score_scale}, where 1 indicates poor quality and 10 indicates excellent quality.
    Consider factors such as readability, efficiency, adherence to best practices, and overall structure.
    </instruction>
    
    <code_snippet>{code}</code_snippet>
    <programming_language>{programming_language}</programming_language>
    <scoring_scale>{score_scale}</scoring_scale>
    
    Rules for generation:
    - Return the answer in **pure JSON format only** — do not include any explanations, comments, or introductory text before or after the JSON.
    - The "overall_score" field must contain a numeric value within the specified scoring scale.
    - The "found_issues" field must be a list of specific issues identified in the code, each described concisely.
    - The "improved_code" field must contain a revised version of the provided code snippet that addresses the identified issues and improves overall quality.
    
    <output>
    <format>JSON</format>
    <fields>overall_score, found_issues, improved_code</fields>
    </output>

"""

    response = client.responses.parse(
        model="gpt-5-mini",
        input=[{"role": "user", "content": prompt}],
    )

    print(response.output_text)


if __name__ == "__main__":
    main()