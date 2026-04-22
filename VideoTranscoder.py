import google.generativeai as genai
from youtube_transcript_api import YouTubeTranscriptApi

# 1. Configuração da API do Gemini
# Consiga sua chave em: https://aistudio.google.com/
GENAI_API_KEY = "SUA_CHAVE_AQUI"
genai.configure(api_key=GENAI_API_KEY)

def get_video_id(url):
    """Extrai o ID do vídeo de uma URL do YouTube."""
    if "v=" in url:
        return url.split("v=")[1].split("&")[0]
    elif "be/" in url:
        return url.split("/")[-1]
    return url

def get_transcript(video_id):
    """Obtém a transcrição do vídeo em português ou inglês."""
    try:
        transcript_list = YouTubeTranscriptApi.list_transcripts(video_id)
        
        # Tenta pegar em português, senão tenta inglês
        try:
            transcript = transcript_list.find_transcript(['pt', 'en'])
        except:
            transcript = transcript_list.find_generated_transcript(['pt', 'en'])
            
        full_text = " ".join([t['text'] for t in transcript.fetch()])
        return full_text
    except Exception as e:
        return f"Erro ao obter transcrição: {e}"

def generate_summary(text):
    """Usa o modelo Gemini para resumir o texto transcrito."""
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    prompt = f"""
    Abaixo está a transcrição de um vídeo do YouTube. 
    Por favor, faça um resumo detalhado e estruturado em tópicos, 
    destacando os pontos principais e a conclusão:
    
    {text}
    """
    
    response = model.generate_content(prompt)
    return response.text

# --- Execução Principal ---
video_url = "URL_DO_VIDEO_AQUI"
v_id = get_video_id(video_url)

print("Extraindo transcrição...")
transcricao = get_transcript(v_id)

if "Erro" not in transcricao:
    print("Gerando resumo com IA...")
    resumo = generate_summary(transcricao)
    print("\n" + "="*30)
    print("RESUMO DO VÍDEO:")
    print("="*30)
    print(resumo)
else:
    print(transcricao)