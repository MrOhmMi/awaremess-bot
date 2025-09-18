import logging
from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from gpt4all import GPT4All

# --- CONFIGURAZIONE ---
TELEGRAM_TOKEN = "8286278001:AAGd10246hOjtjQFKpW-xNMI5P8E19Hrz3I"
bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher(bot)

logging.basicConfig(level=logging.INFO)

# --- PULSANTI PRINCIPALI ---
keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
keyboard.add(KeyboardButton("AWARENESS"))
keyboard.add(KeyboardButton("GUIDELINES"))
keyboard.add(KeyboardButton("LINKS"))
keyboard.add(KeyboardButton("REFLECTION"))
keyboard.add(KeyboardButton("REGISTRATION"))

# --- TESTI COMPLETI ---
TEXTS = {
    "AWARENESS": """Milan's messenger community is very white, dominated by cis men, and heterosexual. ...""",
    "GUIDELINES": """AWAREMESS GUIDELINES La comunità messenger di Milano è molto bianca, dominata da uomini cis, ed eterosessuale. ...""",
    "LINKS": """Link utili / Useful links:
- Zine SUICMC 2023: https://www.suicmc23.ch/_app/immutable/assets/VE_FANZINE_TRANSPHOBIA_SEXISM_AND_SUICMC.eff0e991.pdf
- StarBMA
- Awaremess""",
    "REFLECTION": """Reflection questions / Domande di riflessione:
- How do I react when someone with less privilege expresses criticism or discomfort?
- Do I actively educate myself on how to listen better?
- Am I more comfortable following advice or trusting people similar to me?
- Mi domando regolarmente se tutti i membri di un gruppo si sentono inclus3 o dò la priorità alle persone più simili a me?
- Sono in grado di riconoscere quando qualcosa non va e intervenire con delicatezza?
- Includo voci più silenziose o meno “tipiche”, o mi impegno soprattutto con persone che conosco già?
- Se qualcuno racconta una storia personale di discriminazione, mi concentro sulla sua esperienza o cambio argomento?""",
    "REGISTRATION": """Modalità di iscrizione CMWC 2026 Milano

Intro:
La situazione attuale in cui il nostro mondo si trova, figlia di decenni di colonialismo, è trainata da un capitalismo sempre più aggressivo... 
Come organizzatori dei CMWC 2026 a Milano crediamo nel cambiamento dal basso... 
[...]
METHODOLOGY

Registration for CMWC 2026 is structured as follows:
- No early bird registration
- Registration Fee: 40 euro
- Surcharge (based on income category): Low Income 0€, Lower Middle 20€, Upper Middle 50€, High Income 90€
- 50% surcharge per coprire i costi dell’evento, 50% per iniziative di inclusività
- Opzioni personalizzate: scegliere il sovrapprezzo, donazioni volontarie, supporto personalizzato
- Supporto: email disponibile per ogni problema o domanda
- Disclaimer: partecipazione consapevole e volontaria al sovrapprezzo

Sources / Fonti:
- World Bank: https://datatopics.worldbank.org/world-development-indicators/the-world-by-income-and-region.html
- Numbeo: https://www.numbeo.com/cost-of-living/prices_by_country.jsp?displayCurrency=USD&itemId=105

Description: English version also included in the text above."""
}

# --- INIZIALIZZA GPT4All ---
gpt = GPT4All("ggml-model.bin")  # inserire il percorso del modello GPT4All scaricato

# --- HANDLER PULSANTI ---
@dp.message_handler(lambda message: message.text in TEXTS.keys())
async def send_text(message: types.Message):
    await message.answer(TEXTS[message.text], reply_markup=keyboard)

# --- HANDLER DOMANDE LIBERE CON AI ---
@dp.message_handler()
async def handle_free_text(message: types.Message):
    user_question = message.text
    prompt = "You are an assistant for the CMWC26 Telegram bot. Use the texts below to answer user questions in English or Italian:\n\n"
    for text in TEXTS.values():
        prompt += text + "\n\n"
    prompt += f"Question: {user_question}\nAnswer:"
    response = gpt.generate(prompt, max_tokens=500)
    await message.answer(response, reply_markup=keyboard)

# --- AVVIO BOT ---
if __name__ == "__main__":
    from aiogram import executor
    executor.start_polling(dp, skip_updates=True)

