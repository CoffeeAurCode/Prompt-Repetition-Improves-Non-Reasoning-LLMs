```bash
# Create a virtual environment
python -m venv venv

# Activate the virtual environment
source venv/Scripts/activate

# Install dependencies
pip install -r requirements.txt

# Run the experiment
python Prompt_Repetition_Improves_Non-Reasoning_LLMs.py
```
**Check installed packages**
```bash
cd "c:/Users/BIT/Coding/Prompt Repetition Improves Non-Reasoning LLMs" && source venv/Scripts/activate && pip list 2>/dev/null | head -30
```
**Install HuggingFace datasets library**
```bash
cd "c:/Users/BIT/Coding/Prompt Repetition Improves Non-Reasoning LLMs" && source venv/Scripts/activate && pip install datasets -q 2>&1 | tail -3
```
**Run dataset builder script**
```bash
cd "c:/Users/BIT/Coding/Prompt Repetition Improves Non-Reasoning LLMs" && source venv/Scripts/activate && python build_dataset.py 2>&1
```
**Re-run dataset builder with encoding fix**
```bash
cd "c:/Users/BIT/Coding/Prompt Repetition Improves Non-Reasoning LLMs" && source venv/Scripts/activate && python build_dataset.py 2>&1 | grep -v "^Generating\|trust_remote_code\|Please check\|dataset is based\|If the dataset\|UserWarning\|HF_HUB\|symlinks\|Developer Mode\|docs.microsoft\|HF_TOKEN\|rate limits"
```
**Validate the questions.jason file**
```bash
cd "c:/Users/BIT/Coding/Prompt Repetition Improves Non-Reasoning LLMs" && python -c "import json; d=json.load(open('questions.json', encoding='utf-8')); print(f'Loaded {len(d)} questions'); print('First:', d[0]['question'][:80])"
```
**Delete empty file and re-run script**
```bash
cd "c:/Users/BIT/Coding/Prompt Repetition Improves Non-Reasoning LLMs" && rm questions.json && source venv/Scripts/activate && python build_dataset.py 2>&1 | grep -v "^Generating\|trust_remote_code\|Please check\|dataset is based\|If the dataset\|UserWarning\|HF_HUB\|symlinks\|Developer Mode\|docs.microsoft\|HF_TOKEN\|rate limits\|warnings.warn"
```
**Validate and inspect questions.json**
```bash
cd "c:/Users/BIT/Coding/Prompt Repetition Improves Non-Reasoning LLMs" && python -c "
import json
d = json.load(open('questions.json', encoding='utf-8'))
print(f'Total questions: {len(d)}')
subjects = {}
answers = {}
for q in d:
    subjects[q['subject']] = subjects.get(q['subject'], 0) + 1
    answers[q['answer']] = answers.get(q['answer'], 0) + 1
print('Subject distribution:', json.dumps(subjects, indent=2))
print('Answer distribution:', answers)
print()
print('Sample question #1:')
print(json.dumps(d[0], indent=2, ensure_ascii=False))
"
```
**Create memory directory**
```bash
mkdir -p "C:/Users/BIT/.claude/projects/c--Users-BIT-Coding-Prompt-Repetition-Improves-Non-Reasoning-LLMs/memory"
```
**Check if groq package is installed**
```bash
cd "c:/Users/BIT/Coding/Prompt Repetition Improves Non-Reasoning LLMs" && source venv/Scripts/activate && pip list 2>/dev/null | grep -i groq
```
**Install groq and python-dotenv**
```bash
cd "c:/Users/BIT/Coding/Prompt Repetition Improves Non-Reasoning LLMs" && source venv/Scripts/activate && pip install groq python-dotenv -q 2>&1 | tail -3
```
**List files and check for .gitignore**
```bash
ls "c:/Users/BIT/Coding/Prompt Repetition Improves Non-Reasoning LLMs/" && cat "c:/Users/BIT/Coding/Prompt Repetition Improves Non-Reasoning LLMs/.gitignore" 2>/dev/null || echo "no .gitignore"
```
**Create .gitignore**
```bash
echo "venv/" >> "c:/Users/BIT/Coding/Prompt Repetition Improves Non-Reasoning LLMs/.gitignore"
echo "__pycache__/" >> "c:/Users/BIT/Coding/Prompt Repetition Improves Non-Reasoning LLMs/.gitignore"
echo "*.pyc" >> "c:/Users/BIT/Coding/Prompt Repetition Improves Non-Reasoning LLMs/.gitignore"
echo "*.pyo" >> "c:/Users/BIT/Coding/Prompt Repetition Improves Non-Reasoning LLMs/.gitignore"
echo "*.pyd" >> "c:/Users/BIT/Coding/Prompt Repetition Improves Non-Reasoning LLMs/.gitignore"
echo "*.pyc3" >> "c:/Users/BIT/Coding/Prompt Repetition Improves Non-Reasoning LLMs/.
```
Sanity Check (Cell 2 — no API calls, pure local)


`sample = json.loads(Path("questions.json").read_text(encoding="utf-8"))[0]`
Loads question #1 from the frozen dataset as a Python dict.


`print(build_prompt(sample, 1))   # n=1 → one block`
`print(build_prompt(sample, 2))   # n=2 → same block twice`
Prints the raw text that would be sent to the model. Its only job is to let you visually confirm the prompt looks exactly right before any API call is made. You check:

- Question text is unchanged
- Options are labelled A/B/C/D
- Instruction line is present
- n=2 is just the block repeated verbatim, nothing extra added
**Smoke Test** (Cell 3 — makes one real API call)


`reply = query(build_prompt(sample, 1))`
Sends question #1 as a baseline prompt (n=1) to Groq and gets the raw reply string back.


`print(f"Reply : {reply!r}")`
Shows exactly what the model returned, with `!r` so whitespace/newlines are visible. You're checking the model isn't writing an essay.


`print(f"Parsed: {extract_answer(reply)!r}")`
Runs the regex `"The answer is ([A-D])"` on the reply. If this prints `None`, the model didn't follow the format — you'd need to adjust `MAX_TOKENS` or the system prompt.


`print(f"Correct answer: {sample['answer']!r}")`
Prints the ground truth so you can immediately see if the parsed letter matches — not to grade the model, just to confirm the full pipeline (load → format → call → parse → compare) works end-to-end before running 100 questions.

**Why both?**

- Sanity check = verify formatting logic without spending API quota
- Smoke test = verify the full pipeline with a single cheap call
**Install scipy**
```bash
cd "c:/Users/BIT/Coding/Prompt Repetition Improves Non-Reasoning LLMs" && source venv/Scripts/activate && pip install scipy -q 2>&1 | tail -2
```
**Install matplotlib**
```bash
cd "c:/Users/BIT/Coding/Prompt Repetition Improves Non-Reasoning LLMs" && source venv/Scripts/activate && pip install matplotlib -q 2>&1 | tail -2
```
