Chatbot RAG para Análise de Documentos Técnicos
Descrição: Este projeto utiliza a técnica de RAG (Retrieval-Augmented Generation) para permitir conversas interativas com documentos PDF. Desenvolvido como parte do desafio da DIO, o sistema foca em auxiliar pesquisadores e estudantes a extraírem insights de artigos densos.

💡 Insights de Aprendizado
Embeddings vs Busca por Palavra-chave: Aprendi que transformar texto em vetores permite que a IA entenda o contexto. Se eu perguntar sobre "metabolismo celular", ela encontrará parágrafos que falam de "ATP" e "Glicólise", mesmo que a palavra exata não esteja na pergunta.

Overlap: O uso de sobreposição de texto (chunk_overlap) é crucial para não perdermos o contexto entre um parágrafo e outro durante a divisão do arquivo.