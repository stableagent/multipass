import os
import json
import time
from pathlib import Path
from google import genai
from google.genai import types

DOCS_DIR = Path("docs")
STATE_FILE = Path("docs/_dev/translation_state.json")
AGENTS_FILE = Path("AGENTS_FA.md")
MAX_FILES_PER_RUN = 5

def load_state():
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text(encoding="utf-8"))
    return {"translated": list(), "failed": list()}

def save_state(state):
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, indent=2, ensure_ascii=False), encoding="utf-8")

def get_target_files(translated_list):
    priority_dirs = ["tutorial", "how-to-guides", "explanation", "reference"]
    files = list()
    for extra in ["index.md", "contribute-to-multipass-docs.md"]:
        f_path = DOCS_DIR / extra
        if f_path.exists() and str(f_path) not in translated_list:
            files.append(f_path)

    for p_dir in priority_dirs:
        target_path = DOCS_DIR / p_dir
        if target_path.exists():
            for ext in ("*.md", "*.rst"):
                for f in sorted(target_path.rglob(ext)):
                    if str(f) not in translated_list:
                        files.append(f)
    return files

def clean_model_output(text: str) -> str:
    cleaned = text.strip()
    fence = "`" * 3
    lines = cleaned.splitlines()
    if len(lines) >= 2 and lines[0].strip().startswith(fence) and lines[-1].strip() == fence:
        cleaned = "\n".join(lines[1:-1])
    return cleaned.strip() + "\n"

def validate_syntax(original: str, translated: str) -> bool:
    fence = "`" * 3
    if original.count(fence) != translated.count(fence):
        return False
    if len(translated.strip()) < 50:
        return False
    return True

def main():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable is missing.")

    client = genai.Client(api_key=api_key)
    system_instruction = AGENTS_FILE.read_text(encoding="utf-8") if AGENTS_FILE.exists() else ""

    state = load_state()
    pending_files = get_target_files(state["translated"])

    if not pending_files:
        print("All documentation files have been translated!")
        return

    processed = 0
    for file_path in pending_files[:MAX_FILES_PER_RUN]:
        print(f"Translating: {file_path}")
        original_content = file_path.read_text(encoding="utf-8")

        prompt = (
            "Translate the following Sphinx/MyST documentation file to Persian (Farsi) "
            "strictly following all syntax preservation rules and glossary in your instructions. "
            "Do NOT wrap the output in outer markdown code fences (```). "
            "Preserve all 4-backtick (````) and 3-backtick (```) directives exactly as in the source.\n\n"
            f"--- FILE: {file_path} ---\n{original_content}"
        )

        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=system_instruction,
                    temperature=0.2,
                ),
            )
            translated_content = clean_model_output(response.text)

            if validate_syntax(original_content, translated_content):
                file_path.write_text(translated_content, encoding="utf-8")
                state["translated"].append(str(file_path))
                if str(file_path) in state["failed"]:
                    state["failed"].remove(str(file_path))
                save_state(state)
                processed += 1
                print(f"Successfully translated and saved: {file_path}")
                time.sleep(10)
            else:
                print(f"Validation failed for {file_path}, will retry next run.")
                if str(file_path) not in state["failed"]:
                    state["failed"].append(str(file_path))
                    save_state(state)

        except Exception as e:
            print(f"Stopped due to API limit or error on {file_path}: {e}")
            break

    print(f"Run completed. Total files translated in this batch: {processed}")

if __name__ == "__main__":
    main()
