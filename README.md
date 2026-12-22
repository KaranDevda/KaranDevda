<div align="center">

<img src="./assets/anim_hero.svg" width="100%" alt="Karan Devda, voice AI and full-stack engineer" />

<a href="https://www.linkedin.com/in/karan-devda-6a1b2c/"><img src="./assets/btn_linkedin.svg" alt="LinkedIn" height="46" /></a>
<a href="mailto:karandevda26014@gmail.com"><img src="./assets/btn_email.svg" alt="Email" height="46" /></a>
<a href="https://github.com/KaranDevda?tab=repositories"><img src="./assets/btn_repos.svg" alt="Repositories" height="46" /></a>

<img src="./assets/anim_about.svg" width="100%" alt="About me" />
<img src="./assets/anim_pipeline.svg" width="100%" alt="Voice AI pipeline: caller audio to streaming speech-to-text, an LLM, and streaming text-to-speech, with barge-in and human handoff" />
<img src="./assets/anim_samjho.svg" width="100%" alt="Samjho results: fine-tuned model reaches 0.901 intent macro-F1" />
<a href="https://github.com/KaranDevda?tab=repositories"><img src="./assets/projects.svg" width="100%" alt="Projects: BankSaathi, Samjho, CallSense and Colorize AI" /></a>

### Projects map

```mermaid
flowchart LR
    ME["Karan Devda<br/>public projects"]
    subgraph AI["AI and LLM"]
        SAMJHO["Samjho<br/>Hinglish call intent, LoRA on a Mac"]
        BANK["BankSaathi<br/>Hinglish banking RAG"]
        CALLS["CallSense<br/>post-call multi-agent analysis"]
    end
    subgraph VOICE["Voice and robotics"]
        G1["G1 Robot Voice<br/>offline English and Hindi voice"]
    end
    subgraph VISION["Computer vision"]
        COLOR["Colorize AI<br/>black and white to colour"]
    end
    subgraph WEB["Web apps"]
        ANNAM["Annam<br/>hostel mess, eat or skip"]
        QUEUE["Queue Cure<br/>live clinic queue"]
        ZERODHA["Zerodha Clone<br/>trading dashboard"]
    end
    subgraph PRACTICE["Practice projects"]
        SIMON["Simon Says<br/>memory game"]
        PHP["PHP Login Page<br/>PHP and MySQL"]
        GITPRACTICE["project2<br/>Git workflow practice"]
    end
    ME --> AI
    ME --> VOICE
    ME --> VISION
    ME --> WEB
    ME --> PRACTICE
    SAMJHO ~~~ BANK ~~~ CALLS
    ANNAM ~~~ QUEUE ~~~ ZERODHA
    SIMON ~~~ PHP ~~~ GITPRACTICE

    classDef me fill:#e0e7ff,stroke:#4338ca,stroke-width:2px,color:#1e1b4b
    classDef ai fill:#ede9fe,stroke:#7c3aed,stroke-width:1px,color:#2e1065
    classDef voice fill:#dbeafe,stroke:#2563eb,stroke-width:1px,color:#0f172a
    classDef vision fill:#fce7f3,stroke:#db2777,stroke-width:1px,color:#500724
    classDef web fill:#dcfce7,stroke:#16a34a,stroke-width:1px,color:#052e16
    classDef practice fill:#fef3c7,stroke:#d97706,stroke-width:1px,color:#451a03
    class ME me
    class SAMJHO,BANK,CALLS ai
    class G1 voice
    class COLOR vision
    class ANNAM,QUEUE,ZERODHA web
    class SIMON,PHP,GITPRACTICE practice
```

| Project | Area | What it is |
|---|---|---|
| [Samjho](https://github.com/KaranDevda/LLM) | AI / LLM | Small open model fine-tuned with LoRA on a 16 GB Mac (MLX) to turn Hinglish, Hindi and English call utterances into intent and slot JSON, compared with baselines |
| [BankSaathi](https://github.com/KaranDevda/banksaathi) | AI / RAG | Indian banking Q&A in English, Hindi and Hinglish from official RBI, NPCI and DICGC documents, with citations checked in code and an evaluation harness |
| [CallSense](https://github.com/KaranDevda/CallSense) | AI agents | LangGraph agents turn a support-call transcript into a summary, entities, compliance flags and CRM follow-ups, with a human approving every action (synthetic data) |
| [G1 Robot Voice](https://github.com/KaranDevda/g1robot-voice) | Voice | Offline English and Hindi voice for the G1 robot: wake word, whisper.cpp, rules and a local LLM, streamed speech, talk-over (measured on a Mac) |
| [Colorize AI](https://github.com/KaranDevda/Colorize-AI) | Vision | Colourises black-and-white photos with a pretrained Caffe model through OpenCV |
| [Annam](https://github.com/KaranDevda/Annam) | Web app | Mobile-first hostel mess app: students tap eat or skip so the kitchen cooks to the count |
| [Queue Cure](https://github.com/KaranDevda/queue-cure) | Web app | Real-time clinic queue: reception dashboard and patient waiting-room view kept in sync with Socket.IO |
| [Zerodha Clone](https://github.com/KaranDevda/Zerodha-Clone) | Web app | Trading dashboard clone with React, Node.js/Express and MongoDB |
| [Simon Says Game](https://github.com/KaranDevda/Simon-Says-Game) | Practice | Memory game in HTML, CSS and JavaScript |
| [PHP Login Page](https://github.com/KaranDevda/PHP-Login-Page) | Practice | Login page with PHP sessions and MySQL |
| [project2](https://github.com/KaranDevda/project2) | Practice | Git and GitHub branch, pull request and merge practice |

<img src="./assets/anim_stack.svg" width="100%" alt="Skills" />

<img src="https://github-readme-stats-fast.vercel.app/api?username=KaranDevda&show_icons=true&hide_border=true&bg_color=141936&title_color=ECEEF8&text_color=C6CBE8&icon_color=FFB547&border_radius=16" alt="GitHub stats" width="49%" />
<img src="https://github-readme-stats-fast.vercel.app/api/top-langs/?username=KaranDevda&layout=compact&hide_border=true&bg_color=141936&title_color=ECEEF8&text_color=C6CBE8&border_radius=16" alt="Top languages" width="49%" />
<img src="https://streak-stats.demolab.com/?user=KaranDevda&hide_border=true&background=141936&ring=FFB547&fire=FF5C8A&currStreakLabel=3DD9C1&sideLabels=C6CBE8&currStreakNum=ECEEF8&sideNums=ECEEF8&dates=9AA2CA&stroke=2C3466&border_radius=16" alt="GitHub streak" width="100%" />

<img src="./assets/anim_edu.svg" width="100%" alt="Education and certifications" />

</div>
