# Pré-requisitos
Você precisará instalar estas bibliotecas no seu terminal:
<pre>
<span> Bash </span>
<span>pip install youtube-transcript-api google-generativeai</span>  
</pre>
O Algoritmo
Este código extrai o texto do vídeo e utiliza inteligência artificial para criar um resumo estruturado.

# Como funciona a arquitetura:
Extração de Metadados: O script isola o ID único do vídeo da URL fornecida.

Acesso à API de Legendas: Em vez de "ouvir" o áudio (o que exigiria processamento pesado e bibliotecas como o Whisper), o código acessa as legendas geradas pelo próprio YouTube. Isso é muito mais rápido e consome menos recursos.

Processamento de Linguagem Natural (LLM): O texto bruto é enviado para o modelo gemini-1.5-flash, que tem uma janela de contexto enorme (capaz de ler horas de vídeo transcrito) e organiza o conteúdo de forma lógica.
