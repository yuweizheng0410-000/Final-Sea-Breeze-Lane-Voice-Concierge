# Sea Breeze Lane Voice Concierge

A voice customer-service agent that helps travellers ask about rooms, prices and house rules, and book a stay at a small B&B in Hualien, Taiwan (a fictional inn).

**▶ [Watch the demo video](VIDEO_LINK)**

| Voice question | Price calculation | House rules (RAG) | Booking |
|---|---|---|---|
| ![voice](images/screenshot-main.png) | ![price](images/screenshot-price.png) | ![rag](images/screenshot-rag.png) | ![booking](images/screenshot-booking.png) |

## 1. The problem and who it is for

- **Users:** Taiwanese and foreign travellers planning a trip to Hualien.
- **Problem today:** guests often ask in the evening when nobody answers the phone, and the price of a stay depends on weekends, holidays, long-stay discounts and add-ons.
- **Goal:** let a guest simply speak and get a correct answer in Chinese or English.
- **Strengths:** prices are calculated by code, rules come from the inn's own documents, and a booking is saved only after the guest confirms.

## 2. What it does

- Speak (microphone or audio file) or type a question; answers to voice questions are read aloud.
- Find free rooms and calculate the exact price of a stay.
- Answer detailed house rules with RAG.
- Make a booking: summary first, saved only after confirmation.
- Hand over to staff when the data has no answer.

## 3. How it works

```mermaid
flowchart LR
    U[Guest] -->|voice| A[Whisper ASR<br>school iAI]
    A --> C[OpenCC<br>to Traditional Chinese]
    U -->|text| G[Agent loop<br>Furen-large]
    C --> G
    G --> T[Tools]
    T --> D[(SQLite)]
    T --> R[RAG over guide/<br>Embedding model]
    G --> O[Text answer]
    O -->|voice questions| S[edge-tts<br>synthetic voice]
    S --> U
```

| Part | Technology |
|---|---|
| Speech to text | `Asr` (Whisper large-v3-turbo), school iAI |
| Language model | `Furen-large`, OpenAI-compatible API |
| Retrieval | `Embedding` model, cosine similarity over 19 document sections |
| Text to speech | edge-tts (synthetic voices) |
| Data | SQLite built from CSV files (all fictional) |
| Interface | Python, Gradio, runs locally |

The agent has 7 tools: `get_inn_info`, `search_rooms`, `calculate_stay_cost`, `create_booking_draft`, `confirm_booking`, `search_inn_guide`, `transfer_to_human`.

**The hardest part:** speech recognition is not exact. The model writes Chinese in simplified characters, so the text is converted with OpenCC. The recognised text is shown in the chat so the guest can check it. A booking is never saved in the same message that creates it, and the program (not the prompt) enforces this.

## 4. Results

- **Works well:** spoken questions from an uploaded audio file, spoken replies, price calculation, rule search and booking with confirmation.
- **Not verified:** live microphone recording (no working microphone on the test computer).
- **Limits:** silent audio can be recognised as words such as "you" or "Thank you"; similar-sounding room names can be misheard; new bookings are reset when the program restarts.
- **Next:** silence detection, more room-name aliases, real-time conversation.

## 5. How to run it

1. `pip install -r requirements.txt`
2. Copy `.env.example` to `.env` and add your API keys.
3. `python app.py`
4. Open `http://127.0.0.1:7860`.

## 6. AI tools used

Claude, used in a web chat, to plan and write parts of the code (RAG, voice features) and this README.

## 7. References and credits

- [Course final project guide](https://github.com/dr-chenglung/term-project-guide)
- [Whisper](https://github.com/openai/whisper)
- [edge-tts](https://github.com/rany2/edge-tts)
- [OpenCC Python](https://github.com/yichen0831/opencc-python)
- [Gradio](https://www.gradio.app/)
- [NKUST iAI](https://www.iai.nkust.edu.tw/)

Student: F115118136 鄭淯蔚
