<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 640px)" srcset="assets/hero-mobile-static.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/hero-static.svg">
  <source media="(max-width: 640px)" srcset="assets/hero-mobile.svg">
  <img src="assets/hero.svg" width="100%" alt="Karan Devda. AI Engineer, Voice AI Engineer, Conversational AI Builder, Real-Time AI Systems. A glass orb with a voice at its centre, inside a slowly turning network.">
</picture>

## About me

**I build voice agents that listen, act, and stop talking when you interrupt them.** I work on conversational AI at Bizfy Labs in Indore, India. My own projects cover the full voice loop in English, Hindi and Hinglish, from speech recognition to the backend rules that decide what an agent may do.

[**Projects**](#featured-projects) &nbsp;·&nbsp; [**LinkedIn**](https://www.linkedin.com/in/karandevda/) &nbsp;·&nbsp; [**Email**](mailto:karandevda26014@gmail.com)

## Engineering focus

<table>
  <tr>
    <td width="50%" valign="top"><img src="assets/icons/focus-voice.svg" width="112" alt=""><br><b>Voice AI</b><br>Streaming speech, turn taking, wake words and interruptions.</td>
    <td width="50%" valign="top"><img src="assets/icons/focus-llm.svg" width="112" alt=""><br><b>Language models</b><br>Agents, retrieval with checked citations, and fine-tuned small models.</td>
  </tr>
  <tr>
    <td width="50%" valign="top"><img src="assets/icons/focus-backend.svg" width="112" alt=""><br><b>Backend systems</b><br>Async Python services, WebSockets, and safety rules that live in code.</td>
    <td width="50%" valign="top"><img src="assets/icons/focus-product.svg" width="112" alt=""><br><b>AI products</b><br>Interfaces that show what the AI did, and why.</td>
  </tr>
</table>

## Voice AI architecture

<picture>
  <source media="(max-width: 640px)" srcset="assets/voice-ai-architecture-mobile.svg">
  <img src="assets/voice-ai-architecture.svg" width="100%" alt="One turn of a conversation. You speak, then audio streaming, voice activity detection, speech to text, language model, text to speech and audio output. A barge-in path runs from voice activity detection straight to audio output.">
</picture>

**Built and working:** all six stages, in [AURA](https://github.com/KaranDevda/Aura) and [G1 Robot Voice](https://github.com/KaranDevda/g1robot-voice), including barge-in: speak over the agent and it stops to listen. On open laptop speakers, G1 still stops itself at times. **Still exploring:** the dashed items.

## Featured projects

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/KaranDevda/Aura"><img src="assets/projects/aura.svg" width="100%" alt="AURA: a voice orb hears a request to cancel an order. Identity, eligibility and a clear yes are checked first."></a>
      <h3><a href="https://github.com/KaranDevda/Aura">AURA Voice Studio</a></h3>
      <p>Build, test and run voice agents for customer support. The backend decides when an order may change, not the model.</p>
      <p><b>Silent 110 to 140 ms</b> after you interrupt (3 timed), with 221 automated tests.</p>
      <p><code>FastAPI</code> <code>WebSockets</code> <code>React</code> <code>TypeScript</code></p>
      <p><a href="https://github.com/KaranDevda/Aura#see-it-work">Watch a recorded call</a></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/KaranDevda/g1robot-voice"><img src="assets/projects/g1-robot-voice.svg" width="100%" alt="G1 Robot Voice: a friendly robot that answers to Hey G1, offline, in English and Hindi."></a>
      <h3><a href="https://github.com/KaranDevda/g1robot-voice">G1 Robot Voice</a></h3>
      <p>An offline voice assistant for a robot, with a wake word, fixed safety rules and a local language model.</p>
      <p><b>0.75 to 0.8 s</b> median to the first word in English, live on a MacBook. Not yet run on the robot's hardware.</p>
      <p><code>whisper.cpp</code> <code>llama.cpp</code> <code>Silero VAD</code> <code>Python</code></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/KaranDevda/CallSense"><img src="assets/projects/callsense.svg" width="100%" alt="CallSense: agents extract, check and summarise a finished call, then a person approves the follow-up."></a>
      <h3><a href="https://github.com/KaranDevda/CallSense">CallSense</a></h3>
      <p>Agents turn a finished support call into a summary, compliance flags and follow-ups.</p>
      <p><b>Nothing changes without approval.</b> The tool server checks it again on every write. Accuracy is not measured yet.</p>
      <p><code>LangGraph</code> <code>MCP</code> <code>PostgreSQL</code> <code>Next.js</code></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/KaranDevda/banksaathi"><img src="assets/projects/banksaathi.svg" width="100%" alt="BankSaathi: a Hinglish banking question is answered from RBI and DICGC documents with numbered sources."></a>
      <h3><a href="https://github.com/KaranDevda/banksaathi">BankSaathi</a></h3>
      <p>Answers Indian banking questions in English, Hindi or Hinglish from official RBI and DICGC documents.</p>
      <p><b>No valid source, no answer.</b> Citations are checked in code. Accuracy is not measured yet.</p>
      <p><code>pgvector</code> <code>FastAPI</code> <code>bge-m3</code> <code>Next.js</code></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/KaranDevda/Samjho"><img src="assets/projects/samjho.svg" width="100%" alt="Samjho: the sentence mera order 4521 abhi tak nahi aaya becomes intent order_status, order_id 4521, language hinglish."></a>
      <h3><a href="https://github.com/KaranDevda/Samjho">Samjho</a></h3>
      <p>A small language model, fine-tuned on a laptop, that turns a Hinglish sentence into an intent and its details.</p>
      <p><b>0.892 intent F1</b> on 278 locked tests, against 0.783 before training and 0.868 for a simple baseline.</p>
      <p><code>Qwen2.5</code> <code>LoRA</code> <code>MLX</code> <code>FastAPI</code></p>
      <p><a href="https://huggingface.co/spaces/KaranDevda/samjho">Try it in your browser</a> (first version)</p>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/KaranDevda/queue-cure"><img src="assets/projects/queue-cure.svg" width="100%" alt="Queue Cure: a clinic display shows the token being served and the waiting list updates live."></a>
      <h3><a href="https://github.com/KaranDevda/queue-cure">Queue Cure</a></h3>
      <p>A live clinic queue. Reception calls the next patient, and everyone sees their place and estimated wait.</p>
      <p><b>No page refresh.</b> Every change is pushed to all open screens.</p>
      <p><code>Flask-SocketIO</code> <code>React</code> <code>SQLite</code></p>
    </td>
  </tr>
</table>

<img src="assets/divider.svg" width="100%" alt="">

## Technology stack

| | Used in my public projects |
|---|---|
| <img src="assets/icons/ai.svg" height="40" alt="AI icons"> | **AI:** speech to text, text to speech, LLMs, RAG, conversational AI |
| <img src="assets/icons/languages.svg" height="40" alt="Language icons"> | **Languages:** Python, JavaScript, TypeScript, HTML, CSS |
| <img src="assets/icons/backend.svg" height="40" alt="Backend icons"> | **Backend:** FastAPI, Flask, PostgreSQL, SQLite, MongoDB |
| <img src="assets/icons/frontend.svg" height="40" alt="Frontend icons"> | **Frontend:** React, Next.js, Tailwind CSS, Vite |
| <img src="assets/icons/tools.svg" height="40" alt="Tool icons"> | **Tools:** Git, GitHub, GitHub Actions, VS Code |

**Explored, with no public project yet:** C++, C, and voice on Raspberry Pi.

## Currently building

- **AURA:** testing the interruption rules on real calls, not only generated voices.
- **G1 Robot Voice:** getting the offline pipeline ready for a Raspberry Pi 4.
- **CallSense and BankSaathi:** running the evaluations, so accuracy can be stated and not guessed.

## GitHub activity

<img src="https://raw.githubusercontent.com/KaranDevda/KaranDevda/output/skyline.svg" width="100%" alt="A 3D skyline of my GitHub contributions over the last year">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/KaranDevda/KaranDevda/output/snake-dark.svg">
  <img src="https://raw.githubusercontent.com/KaranDevda/KaranDevda/output/snake.svg" width="100%" alt="A snake moving through my contribution graph">
</picture>

## Connect

Building something with voice or real-time AI? [**Message me on LinkedIn**](https://www.linkedin.com/in/karandevda/) or write to [**karandevda26014@gmail.com**](mailto:karandevda26014@gmail.com).

<img src="assets/footer.svg" width="100%" alt="Fast. Reliable. Natural. Useful. What an AI system has to be.">
