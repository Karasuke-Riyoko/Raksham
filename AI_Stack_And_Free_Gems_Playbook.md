# THE ULTIMATE AI STACK, FREE GEMS, VIDEO/PPT & API PLAYBOOK
**Prepared for:** Team Havoc (`RUDRA`)  
**Purpose:** A single reference manual covering how to orchestrate your paid AI subscriptions without burning tokens, plus the best hidden-gem websites for **non-AI-looking presentations**, **video/motion generation**, **image/diagram generation**, **real datasets/databases**, and **high-limit free API keys**.

---

## PART 1: HOW TO ORCHESTRATE YOUR PAID AI STACK (MAXIMUM EFFICIENCY)

You have access to **Claude, Antigravity, Perplexity, ChatGPT, Gemini Pro, Kimi, and Replit**. The biggest trap when having 7+ tools is pasting your whole project into all of them and wasting hours syncing context.

Instead, run a **Hub-and-Spoke System**:

### 1. The Core Loop (80% of the Work)

| Tool | Role | What It Does Best | NEVER Waste Its Quota On |
| :--- | :--- | :--- | :--- |
| **Claude** | **The Brain / Creative Director** | • Sharp copywriting & narrative flow (cutting fluff into punchy 10-word headlines)<br>• High-taste visual/editorial critique (reviewing a single contact sheet)<br>• Final architecture & rubric strategy | • Writing repetitive Python/bash scripts<br>• Inspecting 15 separate files to learn folder state<br>• Web scraping or bulk file conversions<br>• Back-and-forth micro-edits on one slide at a time |
| **Antigravity** | **The Body / Heavy Executor** | • Running local Python, PowerShell, `python-pptx`, headless Chrome, PDF/image pipelines<br>• Building **1-image Contact Sheets** (`13 slides -> 1 PNG`) so Claude uses 90% fewer tokens<br>• Keeping `CLAUDE_MASTER_RECOVERY_CONTEXT.md` updated<br>• Writing & testing the FastAPI / Streamlit codebase | • Asking for 6 subjective rewrites of a slogan when you already know the exact wording you want from Claude |

### 2. The Specialist Bench (Stateless One-Off Tasks)

| Tool | Role | Exact Workflow |
| :--- | :--- | :--- |
| **Perplexity** | **Citation & Fact-Check Engine** | Use whenever you need **real numbers with verifiable links** (RBI circulars, NPCI UPI stats, MHA/I4C cybercrime reports, academic benchmarks). Ask Perplexity → copy the verified facts + URLs → hand to Claude/Antigravity. |
| **ChatGPT (`o3` / `4o`)** | **The Skeptical Judge / Red-Teamer** | Upload your finished PDF deck and prompt: *"You are an IIT Delhi + I4C + NPCI panel judge grading this against this 100-point rubric. Attack every weak assumption, math gap, or unconvincing claim."* |
| **Kimi** | **The 200-Page PDF Eater** | Drop massive documents (150-page RBI Master Directions, NPCI technical specs, 50-page research papers) into Kimi → extract a 1-page cheat sheet → feed only that 1-page summary to Claude. |
| **Gemini Pro** | **Long-Context & Video/Audio Sandbox** | Drop long YouTube demo videos, 30-minute audio recordings, or huge multi-file dumps when you want zero rate-limit anxiety. |
| **Replit** | **Instant Live Cloud URL for Judges** | Build & test locally on your laptop with Antigravity (fast, works offline), then push the final repo to Replit so judges at the finale can also open a live public URL on their phones. |

### 3. Three Golden Rules so You Never Run Out of Claude Tokens
1. **Always Send Contact Sheets Instead of Individual Slides:** Tell Antigravity to stitch all 13 slides into **one single PNG grid** before uploading to Claude. Reading 1 image costs a fraction of reading 13 PPTX/HTML files.
2. **Start a Fresh Chat Every ~25 Messages:** Long Claude chats re-send the entire conversation history on every single prompt—burning your 5-hour quota 10× faster. Have Antigravity update `CLAUDE_MASTER_RECOVERY_CONTEXT.md` and start a clean chat whenever a thread gets long.
3. **Batch Edits:** Collect 8–10 changes across all slides and send them in **one prompt**, rather than nudging one box per message.

---

## PART 2: PRESENTATIONS THAT DO NOT SCREAM "CHEAP AI TEMPLATE"

Most AI slide generators (Gamma, Canva AI, basic Tome) immediately look generic to hackathon judges because every team uses the same neon-purple gradients and 3-bullet cards. Here is where to get **real editorial, Swiss-grid, and agency-grade slide layouts**:

| Site / Tool | URL | Why It's a Gem |
| :--- | :--- | :--- |
| **Deck.gallery** | `https://deck.gallery` | Curated library of **real, high-design startup pitch decks** and brand presentations (Swiss grids, dark UI bento cards, editorial typography). Best place to steal layout structure. |
| **Chronicle** | `https://chroniclehq.com` | Modern widget-based storytelling tool designed like Linear/Apple slides. Clean dark/light bento blocks that never look like standard PowerPoint. |
| **Pitch (Gallery)** | `https://pitch.com/presentations` | Real VC & product decks with crisp grid alignment and modern typography. |
| **Figma Community Decks** | `https://www.figma.com/community/slide-templates` | Search `"Swiss Grid"`, `"Bento Deck"`, `"Editorial Pitch"`, or `"Dark UI Presentation"`. Free to duplicate and export as PDF/PPTX. |
| **Napkin AI** | `https://www.napkin.ai` | **Free hidden gem for flowcharts:** Paste a short paragraph of text and it instantly generates clean, minimalist, editable node-and-arrow diagrams/visuals you can export as SVG/PNG with transparent backgrounds. |
| **Slidev (`sli.dev`)** | `https://sli.dev` | Developer-first Markdown + Vue/Tailwind slide engine. Lets Antigravity code pixel-perfect interactive slides with live code/diagrams and export straight to PDF/PPTX. |
| **Refero.design & Godly** | `https://refero.design` / `https://godly.website` | Real-world UI screenshots and minimal layout references so your mockup cards look like actual fintech products (Stripe/Linear/Cred style). |
| **Custom HTML/CSS → PPTX (Our Pipeline)** | Local (`build_editable_ppt.py`) | Designing in HTML/CSS Grid + rendering via Headless Chrome (or converting DOM boxes to native PowerPoint shapes) gives you **100% custom typography, exact spacing, and zero template smell**. |

---

## PART 3: VIDEO GENERATION & PRODUCT DEMO MOTION TOOLS

When making a hackathon video or visual demo, **split your video into two types**:
1. **Cinematic B-Roll / Hook (0:00–0:15):** Use AI Video Generators (e.g., showing a realistic scam call or tension hook).
2. **Product / Architecture Demo (0:15–2:00):** **NEVER** use text-to-video AI for UI screens (it garbles text). Use **Programmatic / Screen Motion tools** instead!

### A. Best AI Video Generators (With Good Free Tiers / Open Weights)

| Tool / Model | URL | Best For & Free Tier Info |
| :--- | :--- | :--- |
| **Kling AI** | `https://klingai.com` | **Top-tier realism & physics.** Generous daily free credits (`66 credits/day`). Great for Image-to-Video (generate a crisp still frame first, then animate it in Kling). |
| **Hailuo AI (MiniMax)** | `https://hailuoai.video` | **Insane motion & prompt adherence.** Gives daily free credits and handles human expressions / camera movement smoothly. |
| **Luma Dream Machine** | `https://lumalabs.ai/dream-machine` | **Best for Start-Frame → End-Frame transitions.** Give it Image A and Image B and it morphs/pans between them. Free tier available. |
| **Wan 2.1 (Alibaba)** | `https://wan.video` or HuggingFace Spaces | **#1 Open-Weight Video Model right now.** Completely free on Wan's web portal or HuggingFace Spaces; actually renders readable text in video. |
| **Runway Gen-3 Alpha** | `https://runwayml.com` | Best for **Motion Brush** (painting the exact area of an image you want to move while keeping the rest still). Free trial credits on signup. |
| **Vidu AI & PixVerse** | `https://vidu.studio` / `https://pixverse.ai` | Very fast generation times (`<30 seconds`) with free daily allowances. |
| **Pika (`Pika.art`)** | `https://pika.art` | Great for quick lip-sync, sound effects, and stylized transitions. |

> **Pro Tip for AI Video:** Never go straight from Text-to-Video. Always **generate a razor-sharp still image first** (in Flux or Ideogram), then feed that image into **Kling / Hailuo / Luma (Image-to-Video)** with a simple camera prompt (`"slow push-in camera, subtle head movement"`). It looks 10× cleaner.

### B. Best Tools for UI, Architecture & Hackathon Demo Videos (No AI Garbled Text!)

| Tool | URL | Why You Should Use It |
| :--- | :--- | :--- |
| **Remotion** | `https://www.remotion.dev` | **Secret weapon:** Writes videos in React/CSS. You can tell Antigravity: *"Build a 30-second 60fps animated architecture & UI walkthrough in Remotion"* and render an `.mp4` that looks like an Apple keynote. Free for individuals! |
| **Cursorful / Cap.so** | `https://cursorful.com` / `https://cap.so` | **Free alternatives to Screen Studio.** Records your screen while clicking through your prototype and automatically adds smooth, cinematic zoom-ins on your cursor clicks. |
| **Jitter** | `https://jitter.video` | Like Figma for motion graphics. Animate UI cards, score counters (`0 -> 84`), and warning popups in 5 minutes; export 60fps video or GIF for free. |
| **ElevenLabs / Kokoro-82M / Edge-TTS** | `https://elevenlabs.io` / HuggingFace `Kokoro-82M` | For realistic voiceovers OR generating the **synthetic scammer voice call** for your live demo. (`edge-tts` in Python and `Kokoro-82M` on HuggingFace are **100% free and unlimited**). |

---

## PART 4: IMAGE, ICON & DIAGRAM GEMS (FREE)

| Tool | URL | What to Use It For |
| :--- | :--- | :--- |
| **Recraft V3** | `https://www.recraft.ai` | **#1 for Vector SVGs & Icons.** Unlike Midjourney, Recraft exports **real editable `.svg` vectors** and generates matching icon sets in one exact color palette. Free daily credits. |
| **Ideogram 2.0** | `https://ideogram.ai` | **#1 for Typography & Infographics.** Actually spells text inside images accurately. Great for posters, diagrams, and title cards. Free tier available. |
| **Flux.1 (Dev / Schnell)** | `https://huggingface.co/spaces` or `https://fastflux.co` | Best open-weight photorealistic image model. Run it 100% free on HuggingFace Spaces, Together AI Playground, or Tensor.art. |
| **Eraser.io (`DiagramGPT`)** | `https://www.eraser.io` | Turns code or plain English into clean engineering system architecture diagrams with proper cloud/mobile icons. |
| **Excalidraw / Mermaid** | `https://excalidraw.com` / `https://mermaid.live` | Clean hand-drawn or structured technical flowcharts with zero bloat. |
| **SVGL & Lucide Icons** | `https://svgl.app` / `https://lucide.dev` | Instant copy-paste clean SVG logos of every tech stack (FastAPI, Python, Android, UPI, etc.) and crisp minimalist icons. |

---

## PART 5: DATABASES & DATASETS — WHERE TO GET REAL DATA & STATS

Judges (especially IIT Delhi profs + I4C officers) love when your numbers and validation tests come from **real, named datasets and official Indian government portals**.

### A. Fraud, Financial & Audio Deepfake Datasets (For Training & Benchmarking)

| Dataset / Source | Where to Get It | What Is Inside (And How to Use It in Rudra) |
| :--- | :--- | :--- |
| **PaySim Mobile Money Dataset** | `kaggle.com/datasets/ealaxi/paysim1` | **6.3 million** simulated mobile money transactions (`CASH-OUT`, `TRANSFER`, mule account draining). Use for testing velocity, amount $z$-score, and rapid cash-out detection. |
| **IEEE-CIS Fraud Detection** | `kaggle.com/c/ieee-fraud-detection` | **590,000+** real-world e-commerce/payment transactions from Vesta Corp with rich device + behavioral telemetry features. |
| **ASVspoof 2019 / 2021 / 5** | `https://www.asvspoof.org` (or HuggingFace) | The global gold-standard benchmark for **synthetic/cloned voice vs. bona-fide human speech** across lossy phone codecs. |
| **In-The-Wild Audio Deepfake** | `huggingface.co/datasets/CLAPv2` / `DFADD` | Real-world deepfake voice clips for testing on-device spectral artifact classifiers. |
| **Elliptic AML Graph Dataset** | `kaggle.com/datasets/ellipticco/elliptic-data-set` | 200k+ node transaction graph for testing **mule fan-in / rapid hop graph detection**. |
| **AI4Bharat / Bhashini Datasets** | `https://huggingface.co/ai4bharat` | Open-source Indian language speech & text datasets (Hindi, Tamil, Telugu, etc.) for multilingual scam warning validation. |

### B. Official Indian Cybercrime & UPI Statistics (For Citing in Slides)

| Portal | URL | What You Can Pull From It |
| :--- | :--- | :--- |
| **NPCI UPI Product Statistics** | `https://www.npci.org.in/what-we-do/upi/product-statistics` | Official monthly UPI transaction count (`16+ billion/month`), value (`₹21+ lakh crore/month`), and bank technical decline rates. |
| **RBI DBIE & Annual Report** | `https://dbie.rbi.org.in` | Official RBI digital payment fraud volume & value tables, plus RBI Ombudsman complaint resolution data. |
| **MHA / I4C Annual Report & PIB Releases** | `https://pib.gov.in` (Search `"I4C"` or `"1930 helpline"`) | Official stats from the Ministry of Home Affairs on ₹11,000+ Cr digital fraud losses, NCRP (`cybercrime.gov.in`) complaint volumes, and funds saved via 1930. |
| **Data.gov.in** | `https://data.gov.in` | Open Government Data Platform India — state-wise cybercrime & financial inclusion CSVs. |
| **OpenAlex & PapersWithCode** | `https://openalex.org` / `https://paperswithcode.com` | 250M+ academic papers and leaderboards with open PDFs and code repos. |

---

## PART 6: THE BEST FREE API KEYS (HIGH LIMITS, FAST, ZERO BS)

When building your 48-hour hackathon prototype, you need API keys that **don't ask for a credit card upfront, don't throttle you after 3 clicks, and respond in milliseconds**.

### A. Free LLM, Vision & Audio Inference APIs

| Provider | Where to Get Key | What You Get for Free | Why It's Elite for Hackathons |
| :--- | :--- | :--- | :--- |
| **1. Google AI Studio (Gemini API)** | `https://aistudio.google.com/apikey` | **`gemini-2.5-flash` & `gemini-2.5-pro`** (up to 1,500 req/day free, 1M token context, native audio/video/image input, structured JSON output). | **#1 overall free API.** No credit card needed on the free tier. Can natively listen to audio files, read images, and return strict Pydantic JSON schemas. |
| **2. GroqCloud** | `https://console.groq.com/keys` | **`Llama-3.3-70B`**, **`DeepSeek-R1-Distill`**, **`Llama-3.2-Vision`**, and **`Whisper-large-v3-turbo`** (`14,400 req/day` on several smaller models). | **Blazing speed (`800+ tokens/sec` & `<150ms` time-to-first-token).** Their free `Whisper-large-v3-turbo` endpoint transcribes audio in a blink. |
| **3. Cerebras Cloud** | `https://cloud.cerebras.ai` | Free developer tier (`1M free tokens/day`) for **`Llama-3.3-70B`** and **`Llama-3.1-8B`**. | **Fastest inference in the world (`2,000+ tokens/sec`).** Instant responses for real-time scoring/agent demos. |
| **4. OpenRouter (`:free` models)** | `https://openrouter.ai/keys` | Filter models by `:free` — gives free API access to **30+ models** (`DeepSeek-V3`, `DeepSeek-R1`, `Qwen-2.5-Coder-32B`, `Gemma-3-27B`). | One single OpenAI-compatible API key that lets you swap between 30 free models by changing one string. |
| **5. Mistral La Plateforme** | `https://console.mistral.ai` | Free **"Experiment" tier** (just phone verification, no card) for `Mistral-Small`, `Pixtral-12B` (vision), and `Codestral` (`1 RPS`, `500k tokens/min`). | Huge monthly token allowance on the free Experiment plan; great fallback provider. |
| **6. GitHub Models** | `https://github.com/marketplace/models` | Use your standard **GitHub Personal Access Token** to call `GPT-4o`, `o3-mini`, `DeepSeek-R1`, `Llama-3.3` for free. | Zero signup needed if you already have a GitHub account—great for testing prompts across OpenAI & open models. |
| **7. Cloudflare Workers AI** | `https://dash.cloudflare.com` | **10,000 free neurons/day** via REST API for `Llama`, `Whisper`, `BGE Embeddings`, and `Flux-1-Schnell` image generation. | Includes free serverless **Flux image generation** and **Whisper audio** via a simple REST call. |
| **8. Cohere** | `https://dashboard.cohere.com/api-keys` | Free Trial Key (`1,000 calls/month`) for **`Command-R+`**, **`Embed-v3`**, and **`Rerank-v3.5`**. | If your project ever needs search/RAG, Cohere's `Rerank-v3.5` boosts retrieval accuracy in 3 lines of code. |

### B. Free Web Search, Scraping, Voice & Database APIs

| Provider | URL | Free Tier & Use Case |
| :--- | :--- | :--- |
| **Jina Reader API** | `https://r.jina.ai/https://example.com` | **No API key required!** Just put `https://r.jina.ai/` in front of any URL in your code and it returns clean Markdown text of that webpage for free. |
| **Tavily Search API** | `https://tavily.com` | **1,000 free searches/month** (no credit card). Returns clean, cited JSON results built specifically for AI agents. |
| **Exa.ai / Serper.dev** | `https://exa.ai` / `https://serper.dev` | **2,500 free Google searches** (Serper) or neural semantic search (Exa) on signup. |
| **Sarvam AI / Bhashini** | `https://www.sarvam.ai` / `https://bhashini.gov.in` | **Indian-language AI APIs** (Hindi/regional speech-to-text, translation, and realistic Indian-accent text-to-speech). Free startup/developer credits on signup—massive flex for Indian hackathons. |
| **Supabase / Neon** | `https://supabase.com` / `https://neon.tech` | Free serverless **PostgreSQL + `pgvector`** database with instant auto-generated REST APIs and real-time websockets. |
| **Upstash Redis** | `https://upstash.com` | **10,000 free commands/day** serverless Redis via HTTP REST API (perfect for tracking 24-hour velocity counters or mule account fan-in in Rudra!). |

---

## PART 7: QUICK CHEAT SHEET — "WHAT DO I USE WHEN?"

- **Need to write/refine slide copy or strategy?** → **Claude** (fed via `CLAUDE_MASTER_RECOVERY_CONTEXT.md` + 1-image contact sheet).
- **Need to edit files, run scripts, generate native editable PPTX/PDFs, or code the backend?** → **Antigravity**.
- **Need a real Indian cybercrime/UPI stat with a real source URL?** → **Perplexity** + **NPCI / RBI DBIE / PIB**.
- **Need a clean diagram or flowchart without spending an hour in PowerPoint?** → **Napkin AI** (`napkin.ai`) or **Eraser.io** or **Recraft V3** (for SVG icons).
- **Need a 60fps product/architecture video that looks like an Apple/Linear launch?** → **Remotion** (coded by Antigravity) or **Cursorful / Cap.so** (for smooth cursor zoom recordings) + **Kling AI / Hailuo AI** (for a 5-second cinematic hook).
- **Need fast, free API keys for the 48-hour IIT Delhi finale?** → **Google AI Studio (Gemini 2.5 Flash)** + **GroqCloud (Llama 3.3 70B & Whisper Turbo)** + **OpenRouter (`:free`)** + **Edge-TTS / Sarvam AI** (for Hindi voice alerts).
