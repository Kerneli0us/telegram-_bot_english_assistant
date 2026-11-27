import language_tool_python
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from transformers import pipeline

from config import GRAMMAR_MODEL_NAME

tokenizer = AutoTokenizer.from_pretrained(GRAMMAR_MODEL_NAME)
model = AutoModelForSeq2SeqLM.from_pretrained(GRAMMAR_MODEL_NAME, device_map='cpu')

tool = language_tool_python.LanguageTool('en-US')


def correct_english_word(word: str) -> str:
    matches = tool.check(word)
    if not matches:
        return word
    for match in matches:
        if match.replacements:
            return match.replacements[0]
    return None


def check_grammar(text: str):
    text2text_generator = pipeline("text2text-generation", model=model, tokenizer=tokenizer)
    output = text2text_generator("grammar: " + text)
    return output[0]['generated_text']
