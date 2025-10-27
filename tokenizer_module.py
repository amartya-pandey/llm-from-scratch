import re

class STokenizer():
    def __init__(self, vocab) -> None:
        self.word_to_idx = vocab
        self.idx_to_word = {idx:word for word,idx in vocab.items()}

    def encode(self, text):
        """
        Encode text to ids
        """
        curated = re.split(r'([,.:;?_!—"()\']|--|-|\s)', text)
        curated = [item.strip() for item in curated if item.strip()]
        curated = [item if item else '<|unk|>' for item in self.word_to_idx ]
        id_list = [self.word_to_idx[word] for word in curated]
        return id_list
    
    def decode(self, id_list):
        """
        Decode text from ids
        """
        curated = " ".join([self.idx_to_word[id] for id in id_list])
        curated = re.sub(r'\s+([,.?!"()\'])', r'\1' ,curated)
        return curated
    

if __name__ == '__main__':
    vocab = {}
    with open('vocab.txt', 'r', encoding='utf-8') as f:
        for line in f:
            token, index = line.strip().split('\t')
            vocab[token] = int(index)
            

    
    tokenizer = STokenizer(vocab)

    a = tokenizer.encode('aaaaaaa biiig guyyyyy')
    print(tokenizer.decode(a))
    