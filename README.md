<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/hero-mobile-dark.svg">
  <source media="(max-width: 640px)" srcset="assets/hero-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="100%" alt="Karan Devda. AI Engineer, Voice AI, Real-Time Conversational Systems. A timeline of one voice turn: the caller asks, the agent answers, the caller cuts in and the agent stops.">
</picture>

**I build voice agents that listen, act and stop talking when you interrupt them.** I work on conversational AI at Bizfy Labs in Indore, India. My own projects cover the whole voice loop, from speech recognition and language models to the backend rules that decide what an agent is allowed to do, in English, Hindi and Hinglish.

[LinkedIn](https://www.linkedin.com/in/karandevda/) &nbsp;·&nbsp; [Email](mailto:karandevda26014@gmail.com) &nbsp;·&nbsp; [All repositories](https://github.com/KaranDevda?tab=repositories)

## What I build

<table>
  <tr>
    <td width="50%" valign="top"><b>Voice AI and conversational systems</b><br>Streaming speech in and out, turn taking, interruption handling and wake words.</td>
    <td width="50%" valign="top"><b>LLM applications and RAG</b><br>Hybrid search with checked citations, multi-agent workflows and fine-tuned small models.</td>
  </tr>
  <tr>
    <td width="50%" valign="top"><b>Backend and API engineering</b><br>FastAPI and Flask services, WebSockets, PostgreSQL, and approval checks that live in code.</td>
    <td width="50%" valign="top"><b>AI-powered products</b><br>React and Next.js interfaces that show what the AI did, why, and how long it took.</td>
  </tr>
</table>

## Featured projects

### [AURA Voice Studio](https://github.com/KaranDevda/Aura)

**Build, test and run voice agents for customer support.** The model can ask to cancel an order, but the backend does it only after an identity check, an eligibility check and a clear yes.

<a href="https://github.com/KaranDevda/Aura"><img src="assets/aura-demo.webp" width="100%" alt="Recorded AURA call. The customer asks about a late order in Hinglish, asks to cancel, confirms the phone digits and says yes. Only then is the order cancelled."></a>

<sub>Screen recording at 2.5× speed, using the built-in offline demo and a generated caller voice.</sub>

- **Interruption in two steps:** the agent pauses when it hears speech, then stops only if the words ask for the floor. A cough does not end the reply.
- **Measured on one laptop:** silent 110 to 140 ms after an interruption (3 timed); the model's first token in 157 ms (median of 30 prompts).
- **Tested:** 202 backend and 19 frontend tests. It runs locally and is not hosted yet.

`Python` `FastAPI` `WebSockets` `React` `TypeScript` `SQLite` `Sarvam` `Moss`

### [G1 Robot Voice](https://github.com/KaranDevda/g1robot-voice)

**An offline voice assistant for a robot, in English and Hindi.** Say "Hey G1" once, keep talking, and talk over it when you want it to stop.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/project-g1-dark.svg">
  <img src="assets/project-g1-light.svg" width="100%" alt="G1 Robot Voice pipeline: wake word, whisper.cpp speech to text, rules then a local Llama model, and streamed voice. Talking over the robot makes it stop and listen.">
</picture>

- **Fast enough to talk to:** median 0.75 to 0.8 s from your last word to its first sound in English, and about 1.2 s in Hindi, live on a MacBook.
- **Rules before the model:** maths, time and robot facts get exact answers, and movement is refused unless it is on an approved list.
- **Still open:** it has not run on the Raspberry Pi or ESP32 yet, and on laptop speakers it sometimes interrupts itself.

`Python` `whisper.cpp` `llama.cpp` `Silero VAD` `openWakeWord` `Piper` `Kokoro` `WebSockets`

### [CallSense](https://github.com/KaranDevda/CallSense)

**Turns a finished support call into a summary, compliance flags and follow-up actions.** A person approves each action before it runs.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/project-callsense-dark.svg">
  <img src="assets/project-callsense-light.svg" width="100%" alt="CallSense pipeline: a transcript goes to agents that extract, check rules and summarise. A planner proposes actions, a person approves them, and only then does the CRM change.">
</picture>

- **Approval enforced in the tool server:** every write tool checks the approval again, so a faulty agent still cannot change the CRM.
- **Evidence or nothing:** a compliance flag without a quote from the call is dropped.
- **Status:** 97 tests pass in CI on synthetic calls. The accuracy evaluation has not been run yet.

`Python` `LangGraph` `MCP` `FastAPI` `PostgreSQL` `Next.js`

### [BankSaathi](https://github.com/KaranDevda/banksaathi)

**Answers Indian banking questions in English, Hindi or Hinglish, with sources.** When the official documents do not cover a question, it says so.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/project-banksaathi-dark.svg">
  <img src="assets/project-banksaathi-light.svg" width="100%" alt="BankSaathi flow: questions in English, Hindi or Hinglish go through hybrid search and reranking, and the answer cites official RBI and DICGC sources.">
</picture>

- **Hybrid retrieval:** vector and keyword search, rank fusion, then a cross-encoder picks the best five passages.
- **Citations checked in code:** an answer without a valid source never reaches the user.
- **Status:** built, with 22 unit tests passing in CI. The question set is waiting for human review, so there are no accuracy numbers yet.

`Python` `FastAPI` `pgvector` `bge-m3` `Next.js`

### [Samjho](https://github.com/KaranDevda/Samjho)

**A 1.5B language model fine-tuned on a laptop to understand Hinglish callers.** It turns one sentence into an intent and the details software needs.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/project-samjho-dark.svg">
  <img src="assets/project-samjho-light.svg" width="100%" alt="Samjho example: the sentence mera order 4521 abhi tak nahi aaya becomes intent order_status, order_id 4521, language hinglish.">
</picture>

- **Result:** 0.892 intent macro-F1 on 278 locked test examples. The same model without training scored 0.783, and a TF-IDF baseline scored 0.868.
- **What did not work is written down too:** more synthetic data left intent unchanged and made slot extraction worse.
- **Try it:** [browser demo, first version](https://huggingface.co/spaces/KaranDevda/samjho) · [model](https://huggingface.co/KaranDevda/samjho-1.5b) · [dataset](https://huggingface.co/datasets/KaranDevda/samjho-intents)

`Python` `MLX` `LoRA` `Qwen2.5` `llama.cpp` `FastAPI`

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg">
  <img src="assets/divider-light.svg" width="100%" alt="">
</picture>

## Technical expertise

**Used in my public projects**

| Area | Technologies |
|---|---|
| Languages | Python, JavaScript, TypeScript, SQL, HTML, CSS |
| Voice | Speech to text, text to speech, voice activity detection, wake words, barge-in |
| Language models | RAG, prompt engineering, tool calling, LangGraph, MCP, LoRA fine-tuning, evaluation |
| Backend | FastAPI, Flask, REST APIs, WebSockets, PostgreSQL, pgvector, SQLite, MongoDB |
| Frontend | React, Next.js, Tailwind CSS |
| Tools | Git, GitHub Actions, VS Code, pytest, Hugging Face |

**Learning now:** Python asynchronous programming, streaming LLM inference, and running voice systems in production.

**Explored, with no public project yet:** C, C++, and voice on Raspberry Pi and ESP32 hardware.

## Currently exploring

- Low-latency voice architectures and real-time speech pipelines
- Comparing speech-to-text and text-to-speech models on Hindi and Hinglish
- Voice activity detection and interruptions that work on ordinary speakers
- What a conversational system needs before real customers can rely on it

> Great AI systems aren't just intelligent. They have to be fast, reliable, natural and useful in the real world.

## Let's connect

If you are building voice agents or real-time AI, I would like to hear about it: [LinkedIn](https://www.linkedin.com/in/karandevda/) or [karandevda26014@gmail.com](mailto:karandevda26014@gmail.com).
