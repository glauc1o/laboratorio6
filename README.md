Tarefa 1 – O Motor de Frequências
A função get_stats(vocab) percorre cada palavra do corpus (já segmentada em caracteres separados por espaço), itera sobre todos os pares adjacentes de símbolos e acumula suas frequências ponderadas pela frequência da palavra no corpus.
Validação: o par ('e', 's') atinge contagem 9 (6 de newest + 3 de widest), conforme exigido.

Tarefa 2 – O Loop de Fusão
A função merge_vocab(pair, v_in) recebe o par mais frequente e o vocabulário atual, substitui cada ocorrência isolada desse par pelo token fundido e devolve o vocabulário atualizado. Após 5 iterações com o corpus de exemplo, tokens morfológicos como est</w> emergem naturalmente, demonstrando como o BPE aprende sufixos comuns do idioma.

Tarefa 3 – WordPiece e o significado do prefixo ##
No padrão WordPiece adotado pelo BERT, o prefixo ## em um token indica que aquele pedaço de palavra é uma continuação — ou seja, não começa uma nova palavra, mas se junta ao fragmento anterior. Exemplo: a palavra inconstitucionalmente pode ser segmentada em algo como ['in', '##constitucional', '##mente']. Isso significa que ##constitucional e ##mente são sufixos que se anexam ao token anterior, não palavras independentes.
Por que sub-palavras evitam o travamento do modelo?
Modelos que trabalham com vocabulários de palavras inteiras sofrem do problema OOV (Out-Of-Vocabulary): qualquer palavra não vista no treinamento retorna um token genérico [UNK], e o modelo perde toda a informação semântica dessa palavra. Com a abordagem de sub-palavras (BPE ou WordPiece), qualquer palavra pode ser decomposta em fragmentos menores que já existem no vocabulário —
no limite, em caracteres individuais. Assim:

Palavras raras como inconstitucionalmente são representadas por partes conhecidas (in, ##constitucional, ##mente), preservando significado. O vocabulário permanece compacto (32 000–37 000 tokens) sem sacrificar a cobertura. O modelo nunca encontra um token completamente desconhecido, o que elimina o travamento e mantém a qualidade das representações mesmo para neologismos, termos técnicos ou palavras em outras línguas.

Durante a Tarefa 2, partes do código geradas por meio da IA Generativa, Claude, foram revisadas por Gláucio Monteiro, sendo essa a função merge_vocab().