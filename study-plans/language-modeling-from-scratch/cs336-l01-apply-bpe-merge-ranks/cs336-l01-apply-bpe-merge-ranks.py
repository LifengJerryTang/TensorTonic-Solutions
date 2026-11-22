def encode(text: str, merges: list[list[int]]) -> list[int]:
    """
    Returns token IDs after applying the ordered merge rules.
    """

    text_byte_vals = get_byte_vals_of_text(text)

    for merge in merges:
        merge_rule_pair = (merge[0], merge[1])

        new_byte_vals = []

        print("text byte vals", text_byte_vals)

        i = 0

        while i < len(text_byte_vals):
            if i < len(text_byte_vals) - 1 and merge_rule_pair == (text_byte_vals[i], text_byte_vals[i + 1]):
                new_byte_vals.append(merge[2])
                i += 2
            else:
                new_byte_vals.append(text_byte_vals[i])
                i += 1

        
        text_byte_vals = new_byte_vals

    return text_byte_vals
    
def decode(ids: list[int], vocab: dict[int, list[int]]) -> str:
    """
    Returns the text reconstructed from the token bytes.
    """
    tokens = []

    for id in ids:
        if id in vocab:
            tokens.extend(vocab[id])
        else:
            tokens.append(id)

    return bytes(tokens).decode("utf-8")


def get_byte_vals_of_text(text: str) -> list:
    return list(text.encode("utf-8"))