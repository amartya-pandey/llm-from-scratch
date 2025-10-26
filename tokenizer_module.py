import re

class STokenizer():
    def __init__(self, vocab) -> None:
        self.word_to_idx = vocab
        self.idx_to_word = {idx:word for word,idx in vocab}

    def encode(self, text):
        """
        Encode text to ids
        """
        curated = re.split(r'([,.:;?_!—"()\']|--|-|\s)', text)
        curated = [item.strip() for item in curated if item.strip()]
        id_list = [self.word_to_idx[word] for word in curated]
        return id_list
    
    def decode(self, id_list):
        """
        Decode text from ids
        """
        curated = " ".join([self.idx_to_word[id] for id in id_list])
        curated = re.sub(r'\s+([,.?!"()\'])', r'\1' ,curated)
        return curated