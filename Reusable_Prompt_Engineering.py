import os
from openai import OpenAI
from dotenv import load_dotenv
import json
import textwrap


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

    response = client.responses.parse(
        prompt={
            "id": "pmpt_690f0c921b1081909590eb0e61178f2f03baad3acc54e838",
            "version": "1",
            "variables": {
                "code": code,
                "programming_language": programming_language,
                "score_scale": score_scale
            }
        }
    )

    def format_and_print_response(resp):
        text = getattr(resp, "output_text", None) or getattr(resp, "text", None) or ""

        if not isinstance(text, str):
            try:
                print(json.dumps(text, indent=2, ensure_ascii=False))
                return
            except Exception:
                text = str(text)

        try:
            parsed = json.loads(text)

            def pretty_print(obj, indent_level=0):
                prefix = " " * (indent_level * 2)
                if isinstance(obj, dict):
                    for k, v in obj.items():
                        # Klucz
                        print(f"{prefix}{k}:")
                        # Wartość — rekurencyjnie
                        pretty_print(v, indent_level + 1)
                elif isinstance(obj, list):
                    for i, item in enumerate(obj):
                        print(f"{prefix}- [{i}]")
                        pretty_print(item, indent_level + 1)
                elif isinstance(obj, str):
                    # Jeśli string zawiera nowe linie — wypisz go jako surowy blok
                    if "\n" in obj:
                        lines = obj.splitlines()
                        for line in lines:
                            print(f"{prefix}{line}")
                    else:
                        # krótki string — wypisz bez dodatkowego JSON-escape
                        print(f"{prefix}{obj}")
                else:
                    # Dla innych typów używamy json.dumps dla ładnego formatu
                    try:
                        dump = json.dumps(obj, ensure_ascii=False)
                    except Exception:
                        dump = str(obj)
                    print(f"{prefix}{dump}")

            pretty_print(parsed)
            return
        except Exception:
            # nie JSON — zawijanie długich linii
            if not text:
                print("")
                return
            wrapped_lines = []
            for line in text.splitlines() or [text]:
                if len(line) <= 100:
                    wrapped_lines.append(line)
                else:
                    wrapped_lines.extend(textwrap.wrap(line, width=100))
            print("\n".join(wrapped_lines))

    format_and_print_response(response)


if __name__ == "__main__":
    main()