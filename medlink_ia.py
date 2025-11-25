import os
from dotenv import load_dotenv

from elevenlabs.client import ElevenLabs
from elevenlabs.conversational_ai.conversation import Conversation
from elevenlabs.conversational_ai.default_audio_interface import DefaultAudioInterface

# Charger les variables d'environnement
load_dotenv()

AGENT_ID = os.getenv("AGENT_ID")
API_KEY = os.getenv("API_KEY")  # ou ELEVENLABS_API_KEY selon ton .env

if not AGENT_ID:
    raise ValueError("AGENT_ID manquant dans le fichier .env")
if not API_KEY:
    print("⚠️ Aucun API_KEY trouvé : l'agent doit alors être PUBLIC sans auth.")

# Créer le client ElevenLabs
client = ElevenLabs(api_key=API_KEY)

# --- Callbacks (pour afficher ce qu'il se passe) ---

def print_agent_response(response: str):
    print(f"Agent: {response}")

def print_interrupted_response(original: str, corrected: str):
    print(f"[Agent interrompu] {corrected}")

def print_user_transcript(transcript: str):
    print(f"User: {transcript}")

# --- Conversation temps réel ---

conversation = Conversation(
    client=client,
    agent_id=AGENT_ID,
    requires_auth=True,                     # False si ton agent est public
    audio_interface=DefaultAudioInterface(),
    callback_agent_response=print_agent_response,
    callback_agent_response_correction=print_interrupted_response,
    callback_user_transcript=print_user_transcript,
)

# Lancer la session (bloque jusqu'à Ctrl+C)
conversation.start_session()
