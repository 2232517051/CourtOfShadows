## Normalize display punctuation without changing save keys, dialogue IDs or tags.
init 100 python:
    _previous_text_replacement = config.replace_text
    _display_quote_translation = str.maketrans("「」『』﹁﹂﹃﹄", "“”‘’“”‘’")

    def normalize_display_quotes(text):
        if _previous_text_replacement is not None:
            text = _previous_text_replacement(text)
        return text.translate(_display_quote_translation)

    config.replace_text = normalize_display_quotes
