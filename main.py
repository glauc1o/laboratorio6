# TAREFA 1: O Motor de Frequências

vocab = {
    'l o w </w>': 5,
    'l o w e r </w>': 2,
    'n e w e s t </w>': 6,
    'w i d e s t </w>': 3
}


def get_stats(vocab):
    pairs = {}
    for word, freq in vocab.items():
        symbols = word.split()
        for i in range(len(symbols) - 1):
            pair = (symbols[i], symbols[i + 1])
            pairs[pair] = pairs.get(pair, 0) + freq
    return pairs


# Validação da Tarefa 1
print("=" * 60)
print("TAREFA 1 - Validação do Motor de Frequências")
print("=" * 60)
stats = get_stats(vocab)
best_pair = max(stats, key=lambda p: stats[p])
print(f"Par mais frequente: {best_pair} → contagem: {stats[best_pair]}")
print(f"Contagem do par ('e', 's'): {stats.get(('e', 's'), 0)}")
assert stats[('e', 's')] == 9, "ERRO: contagem de ('e','s') deveria ser 9!"
print(" Validação OK: ('e', 's') = 9\n")

# TAREFA 2: O Loop de Fusão

import re

def merge_vocab(pair, v_in):
    v_out = {}
    bigram = re.escape(' '.join(pair))         
    pattern = re.compile(r'(?<!\S)' + bigram + r'(?!\S)')
    replacement = ''.join(pair)             
    for word in v_in:
        new_word = pattern.sub(replacement, word)
        v_out[new_word] = v_in[word]
    return v_out


print("=" * 60)
print("TAREFA 2 - Loop Principal de Treinamento (K=5 iterações)")
print("=" * 60)

num_merges = 5
for i in range(num_merges):
    stats = get_stats(vocab)
    best = max(stats, key=lambda p: stats[p])
    vocab = merge_vocab(best, vocab)
    print(f"\nIteração {i + 1}:")
    print(f"  Par fundido → {best}")
    print(f"  Vocabulário atualizado:")
    for word, freq in vocab.items():
        print(f"    '{word}': {freq}")

print("\n Após 5 iterações é possível observar tokens morfológicos")
print("  como o sufixo 'est</w>' sendo formado.\n")

#TAREFA 3: Integração Industrial e WordPiece

print("=" * 60)
print("TAREFA 3 - WordPiece com BERT Multilingual")
print("=" * 60)

try:
    from transformers import AutoTokenizer

    tokenizer = AutoTokenizer.from_pretrained("bert-base-multilingual-cased")

    frase = "Os hiper-parâmetros do transformer são inconstitucionalmente difíceis de ajustar."
    tokens = tokenizer.tokenize(frase)

    print(f"\nFrase: {frase}")
    print(f"\nTokens WordPiece:\n{tokens}")

except ImportError:
    print("AVISO: biblioteca 'transformers' não instalada.")
    print("Execute: pip install transformers")
    print("A Tarefa 3 requer conexão à internet para baixar o modelo.\n")