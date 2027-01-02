<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 640px), (prefers-reduced-motion: reduce) and (min-width: 768px) and (max-width: 940px)" srcset="assets/hero-mobile.svg#still">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/hero.svg#still">
  <source media="(max-width: 640px), (min-width: 768px) and (max-width: 940px)" srcset="assets/hero-mobile.svg">
  <img src="assets/hero.svg" width="100%" alt="Karan Devda, Voice AI Engineer. Building intelligent real-time conversational systems. STT, TTS, LLMs, real-time systems. A glass globe with a voice wrapped round its equator, inside a small neural network.">
</picture>

<p align="center">
  <b>Karan Devda</b><br>
  Voice AI Engineer | AI Engineer<br>
  Building real-time conversational AI systems at Bizfy Labs.
</p>

<p align="center">
  <a href="#featured-projects"><b>Projects</b></a> &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="https://www.linkedin.com/in/karandevda/"><b>LinkedIn</b></a> &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="mailto:karandevda26014@gmail.com"><b>Email</b></a>
</p>

## About me

**I'm building intelligent voice systems that listen, understand, respond, and adapt in real time.**

My work covers the whole conversational pipeline: speech recognition, language-model reasoning, speech synthesis, interruption handling, streaming over WebSockets, and measuring where the time goes. Most of it runs in English, Hindi and Hinglish, because that is how people in India talk on a call.

I work at Bizfy Labs in Indore, India, and hold a B.Tech in Computer Science (AI and ML), class of 2026.

## Engineering focus

<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 640px), (prefers-reduced-motion: reduce) and (min-width: 768px) and (max-width: 940px)" srcset="assets/engineering-focus-mobile.svg#still">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/engineering-focus.svg#still">
  <source media="(max-width: 640px), (min-width: 768px) and (max-width: 940px)" srcset="assets/engineering-focus-mobile.svg">
  <img src="assets/engineering-focus.svg" width="100%" alt="Four areas. Voice AI and conversational systems: turn taking, wake words, barge-in. Real-time communication: audio and text over one WebSocket. LLMs and agentic applications: tools, retrieval, fine-tuned models. Backend and AI infrastructure: async Python, state, safety rules.">
</picture>

## Voice AI architecture

<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 640px), (prefers-reduced-motion: reduce) and (min-width: 768px) and (max-width: 940px)" srcset="assets/voice-architecture-mobile.svg#still">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/voice-architecture.svg#still">
  <source media="(max-width: 640px), (min-width: 768px) and (max-width: 940px)" srcset="assets/voice-architecture-mobile.svg">
  <img src="assets/voice-architecture.svg" width="100%" alt="One turn of a voice conversation. 1, the user speaks. 2, the microphone stream crosses a full-duplex WebSocket. 3, speech-to-text. 4, the language model streams a reply or asks for a tool. 5, backend code decides whether the tool runs. 6, text-to-speech starts at the first sentence. 7, streaming audio returns over the same WebSocket. 8, the user hears it. Barge-in stops playback, cancels the reply and updates conversation state. AURA's median stage times: 522 ms from end of speech to final text, 157 ms to the model's first token, 365 ms from first sentence to first sound.">
</picture>

This is the loop inside [AURA](https://github.com/KaranDevda/Aura). Three decisions shape it:

- **Interrupting takes two steps.** A voice over the agent pauses it at once. Words like "wait" or "ruko" cancel the reply. After a cough or a "haan, achha", it carries on from the same word.
- **State keeps what was heard, not what was written.** After an interruption, the model is told where the caller stopped listening.
- **The model asks and the backend decides.** A tool call is a request, and plain code can refuse it.

[Full architecture](https://github.com/KaranDevda/Aura/blob/main/docs/ARCHITECTURE.md) &nbsp;·&nbsp; [How the timings were measured](https://github.com/KaranDevda/Aura/blob/main/docs/BENCHMARK.md)

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/divider.svg#still">
  <img src="assets/divider.svg" width="100%" alt="">
</picture>

## Featured projects

### [AURA Voice Studio](https://github.com/KaranDevda/Aura)

A studio to build, test and run voice agents that handle customer support calls.

<a href="https://github.com/KaranDevda/Aura"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 640px), (prefers-reduced-motion: reduce) and (min-width: 768px) and (max-width: 940px)" srcset="assets/projects/aura-mobile.svg#still"><source media="(prefers-reduced-motion: reduce)" srcset="assets/projects/aura.svg#still"><source media="(max-width: 640px), (min-width: 768px) and (max-width: 940px)" srcset="assets/projects/aura-mobile.svg"><img src="assets/projects/aura.svg" width="100%" alt="Illustration. The customer starts to speak while AURA is talking, and AURA falls silent in 110 to 140 ms. Beside it, a request to cancel an order passes three checks: the phone digits match, the order can still be cancelled, and the customer gives a clear yes. Only then does the backend change it."></picture></a>

**The problem:** callers mix Hindi and English, and most voice bots answer slowly, talk over people, or claim to have done things they did not do.

- **Barge-in:** silent 110 to 140 ms after the customer starts to speak, in three timed interruptions on one laptop.
- **Safe actions:** an order is cancelled only after an identity check, an eligibility check and a clear yes.
- **Evidence:** every call keeps its transcript, its actions and a timeline in milliseconds. 221 automated tests cover the system.

`Python` `FastAPI` `WebSockets` `React` `TypeScript` `SQLite`

<a href="https://github.com/KaranDevda/Aura#see-it-work"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/projects/aura-call-still.webp"><img src="assets/projects/aura-call.webp" width="100%" alt="Screen recording of AURA. A customer asks in Hinglish about a late order, then asks to cancel it. AURA looks up the order, asks for the last four digits of the phone number, waits for a yes, then cancels the order and reads out the reference."></picture></a>

<sub>A real screen recording at 2.5× speed. The customer's voice is generated, and the replies come from AURA's built-in offline demo, not a live model. AURA runs in the browser; phone calls are not built yet.</sub>

### [G1 Robot Voice](https://github.com/KaranDevda/g1robot-voice)

An offline voice assistant for a robot, in English and Hindi.

<a href="https://github.com/KaranDevda/g1robot-voice"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 640px), (prefers-reduced-motion: reduce) and (min-width: 768px) and (max-width: 940px)" srcset="assets/projects/g1-voice-mobile.svg#still"><source media="(prefers-reduced-motion: reduce)" srcset="assets/projects/g1-voice.svg#still"><source media="(max-width: 640px), (min-width: 768px) and (max-width: 940px)" srcset="assets/projects/g1-voice-mobile.svg"><img src="assets/projects/g1-voice.svg" width="100%" alt="Illustration of a robot face with a waveform for a mouth. Four steps run on one machine with no internet: it wakes on Hey G1, hears with whisper.cpp, thinks with Llama 3.2 3B and speaks with Maya 2. From your last word to its first sound, live on a MacBook: English 0.8 seconds or less, Hindi about 2.2 seconds."></picture></a>

**The problem:** a robot cannot count on an internet connection, and a small local model will invent facts if nothing stops it.

- **Two recognisers:** one for English and one for Hindi. The surer one decides the language of the reply.
- **Rules before the model:** maths, time and facts about the robot get fixed answers. Movement is refused unless it is on an approved list.
- **Barge-in on open laptop speakers:** 5 of 5 interruptions caught in the latest live test. It also stopped by itself in 1 of 4 silent rounds, which is still being worked on.

`Python` `whisper.cpp` `llama.cpp` `Silero VAD` `ONNX Runtime` `WebSockets`

<sub>Measured on a MacBook. The target hardware, a Raspberry Pi 4 with an ESP32, has not been tested yet. <a href="https://github.com/KaranDevda/g1robot-voice/blob/main/STATUS.md">Every test result</a></sub>

### [CallSense](https://github.com/KaranDevda/CallSense)

<a href="https://github.com/KaranDevda/CallSense"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 640px), (prefers-reduced-motion: reduce) and (min-width: 768px) and (max-width: 1080px)" srcset="assets/projects/callsense-wide.svg#still"><source media="(prefers-reduced-motion: reduce)" srcset="assets/projects/callsense.svg#still"><source media="(max-width: 640px), (min-width: 768px) and (max-width: 1080px)" srcset="assets/projects/callsense-wide.svg"><img src="assets/projects/callsense.svg" align="right" alt="Illustration. In a finished call, the line Share the OTP is linked to rule R1, never ask for an OTP. A person then approves the follow-up."></picture></a>

Agents that turn a finished support call into a summary, compliance flags and follow-ups.

**The problem:** a model can draft all of that, but it can also invent a violation or change the wrong record.

**How it works:** five LangGraph agents read the call. A flag with no matching quote is dropped, and the MCP tool server checks for a person's approval again on every write.

`LangGraph` `MCP` `FastAPI` `PostgreSQL` `Next.js`

<sub>97 automated tests. Its accuracy has not been evaluated yet.</sub>

<br clear="all">

### [Samjho](https://github.com/KaranDevda/Samjho)

<a href="https://github.com/KaranDevda/Samjho"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 640px), (prefers-reduced-motion: reduce) and (min-width: 768px) and (max-width: 1080px)" srcset="assets/projects/samjho-wide.svg#still"><source media="(prefers-reduced-motion: reduce)" srcset="assets/projects/samjho.svg#still"><source media="(max-width: 640px), (min-width: 768px) and (max-width: 1080px)" srcset="assets/projects/samjho-wide.svg"><img src="assets/projects/samjho.svg" align="right" alt="Illustration. The sentence mera order 4521 abhi tak nahi aaya goes through a 1.5B model on a laptop and becomes intent order_status, order_id 4521, language hinglish."></picture></a>

A small language model, fine-tuned on a laptop, that turns a Hinglish sentence into an intent and its details.

**The problem:** large models can do this at a cost for every call. Samjho tests how far a small one can go.

**Result:** 0.892 intent F1 on 278 locked test sentences, up from 0.783 before training. A simple TF-IDF baseline reaches 0.868, and still extracts details better.

`Qwen2.5 1.5B` `LoRA` `MLX` `FastAPI`

<sub><a href="https://huggingface.co/KaranDevda/samjho-1.5b">Model</a> · <a href="https://huggingface.co/spaces/KaranDevda/samjho">Try the first version in your browser</a></sub>

<br clear="all">

### [BankSaathi](https://github.com/KaranDevda/banksaathi)

<a href="https://github.com/KaranDevda/banksaathi"><picture><source media="(prefers-reduced-motion: reduce) and (max-width: 640px), (prefers-reduced-motion: reduce) and (min-width: 768px) and (max-width: 1080px)" srcset="assets/projects/bank-saathi-wide.svg#still"><source media="(prefers-reduced-motion: reduce)" srcset="assets/projects/bank-saathi.svg#still"><source media="(max-width: 640px), (min-width: 768px) and (max-width: 1080px)" srcset="assets/projects/bank-saathi-wide.svg"><img src="assets/projects/bank-saathi.svg" align="right" alt="Illustration. A Hinglish question about KYC documents is searched by meaning and by keyword. The results are merged into the best five sources, and the answer carries numbered citations."></picture></a>

Answers Indian banking questions in English, Hindi or Hinglish from official RBI and DICGC documents.

**The problem:** a general chatbot may guess, and a wrong answer about money is worse than none.

**How it works:** two searches are merged and reranked down to five sources. Code checks every citation, and an answer without a valid one is withheld.

`pgvector` `bge-m3` `FastAPI` `PostgreSQL` `Next.js`

<sub>22 automated tests. Its accuracy has not been evaluated yet.</sub>

<br clear="all">

Also: [Queue Cure](https://github.com/KaranDevda/queue-cure), a clinic queue that updates every open screen live over Socket.IO.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/divider.svg#still">
  <img src="assets/divider.svg" width="100%" alt="">
</picture>

## Tech stack

<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 640px), (prefers-reduced-motion: reduce) and (min-width: 768px) and (max-width: 940px)" srcset="assets/tech-stack-mobile.svg#still">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/tech-stack.svg#still">
  <source media="(max-width: 640px), (min-width: 768px) and (max-width: 940px)" srcset="assets/tech-stack-mobile.svg">
  <img src="assets/tech-stack.svg" width="100%" alt="Voice AI: speech-to-text, text-to-speech, WebSockets, streaming audio, voice agents. AI and LLMs: Python, LLM APIs, RAG, prompt engineering, MCP, LangGraph agents, LoRA fine-tuning, Hugging Face. Backend: FastAPI, Flask, REST APIs, PostgreSQL, SQLite, MongoDB. Frontend: React, Next.js, TypeScript, JavaScript, HTML, CSS. Engineering tools: Git, GitHub, GitHub Actions, pytest.">
</picture>

## GitHub activity

<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 640px), (prefers-reduced-motion: reduce) and (min-width: 768px) and (max-width: 940px)" srcset="https://raw.githubusercontent.com/KaranDevda/KaranDevda/output/contributions-mobile.svg#still">
  <source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/KaranDevda/KaranDevda/output/contributions.svg#still">
  <source media="(max-width: 640px), (min-width: 768px) and (max-width: 940px)" srcset="https://raw.githubusercontent.com/KaranDevda/KaranDevda/output/contributions-mobile.svg">
  <img src="https://raw.githubusercontent.com/KaranDevda/KaranDevda/output/contributions.svg" width="100%" alt="My GitHub contributions over recent months, drawn as a sound wave with one bar for each day.">
</picture>

<sub>One bar for each day, redrawn daily from GitHub's own data by <a href=".github/scripts/activity.py">a small script in this repository</a>.</sub>

## Currently exploring

<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 640px), (prefers-reduced-motion: reduce) and (min-width: 768px) and (max-width: 940px)" srcset="assets/research-notes-mobile.svg#still">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/research-notes.svg#still">
  <source media="(max-width: 640px), (min-width: 768px) and (max-width: 940px)" srcset="assets/research-notes-mobile.svg">
  <img src="assets/research-notes.svg" width="100%" alt="Four research notes. Low-latency voice AI: about half a second of every AURA turn is a planned pause, to tell a finished sentence from a breath. How short can it get? Multilingual conversational systems: in a live test of 20 sentences on a laptop mic, G1 misheard 6% of English words and 29% of Hindi words. Why? Real-time streaming architectures: sound arrives while the agent is talking. Is it a person, a television, or the agent hearing itself? Agentic conversational applications: a model can propose an action. Which checks have to live in code, where no prompt can talk its way past them?">
</picture>

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/divider.svg#still">
  <img src="assets/divider.svg" width="100%" alt="">
</picture>

## Connect with me

If you are building something with voice or real-time AI, I would like to hear about it.

[**GitHub**](https://github.com/KaranDevda) &nbsp;&nbsp;·&nbsp;&nbsp; [**LinkedIn**](https://www.linkedin.com/in/karandevda/) &nbsp;&nbsp;·&nbsp;&nbsp; [**karandevda26014@gmail.com**](mailto:karandevda26014@gmail.com)

<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 640px), (prefers-reduced-motion: reduce) and (min-width: 768px) and (max-width: 940px)" srcset="assets/footer-mobile.svg#still">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/footer.svg#still">
  <source media="(max-width: 640px), (min-width: 768px) and (max-width: 940px)" srcset="assets/footer-mobile.svg">
  <img src="assets/footer.svg" width="100%" alt="Building systems that make AI feel human.">
</picture>
