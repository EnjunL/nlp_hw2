import os
from openpyxl import load_workbook
from collections import Counter
import Levenshtein

EXCEL_FILE = os.path.abspath("./martin_luther_speech.xlsx");

def build_vocabs() -> Counter:
    # Load the Excel file content & append the speech into 1 continous string
    wb = load_workbook(EXCEL_FILE);
    sheet = wb.active;
    values = [
        row[0] for row in sheet.iter_rows(values_only=True)
        if row and row[0] is not None
    ];
    text = " ".join(map(str, values));
    wb.close();

    # Create the vocab frequency map
    vocab_map = Counter(text.split());
    return vocab_map;

def autocomplete_autocorrect(
    query: str,
    vocab_map: Counter,
    probs: dict[str, float],
    corpus: str
):
    # Word exists in vocab (correct word/spelling)
    if query in vocab_map:
        prob = probs.get(query);
        print(f'"{query}" is a complete and correct word as per corpus {corpus}, and its probability is {prob:.6f}.');
        return;

    # Compute Levenshtein distance against all words
    candidates = [(Levenshtein.distance(query, word), word) for word in vocab_map.keys()];
    candidates.sort(key=lambda x: x[0]);

    # Take top 5 words with smallest Levenshtein distance to query
    candidates = candidates[:5];

    # Print the top 5 closest words
    for _, word in candidates:
        prob = probs.get(word);
        print(f'"{query}" is not a complete word, but "{word}" is the closest word as per corpus {corpus}, and its probability is {prob:.6f}.');


if __name__ == '__main__':
    vocab_map = build_vocabs();

    # Compute the relative frequency of each unique word & thus its probability
    N = len(vocab_map);
    probs = {word: count / N for word, count in vocab_map.items()};

    autocomplete_autocorrect("Misisipi", vocab_map, probs, "MLK");
    autocomplete_autocorrect("discipl", vocab_map, probs, "MLK");
    autocomplete_autocorrect("Emancipa", vocab_map, probs, "MLK");
