# 🛑 Controle AL6 — AI writes, you decide what gets sent

[![Controle AL6 — You make the call](guia/assets/banner-en.jpg)](https://inematds.github.io/controle-al6/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

**[Download kit (ZIP)](https://inematds.github.io/controle-al6/arquivos/controle-al6.zip) · [Read the PDF in Portuguese](https://inematds.github.io/controle-al6/arquivos/IA_Controle_AL6.pdf)**

## What it is

You want AI to do its work and improve while keeping the rules you set under your control. Controle AL6 is a free simulation that runs on your computer. The AI proposes changes to a customer service case and goes through four safeguards (permissions outside its control, isolated testing, independent review with quarantine, and an external pause). It’s for anyone who uses AI or decides how it’s used. All it needs is Python 3. The simulation is for learning. It sends nothing and provides no protection for real AI systems.

## 📖 User guide

Full guide (overview and step-by-step instructions) — **https://inematds.github.io/controle-al6/guia/en/**

Build it from scratch with **[PLAYBOOK.md](PLAYBOOK.md)**

🎬 Video (in Portuguese): [If an AI creates the next AI, who decides when it’s ready?](https://www.youtube.com/watch?v=5hjeEPI6uCw) (3:47)

🎬 Video (in Portuguese): [Who gave AI the right to hit send?](https://www.youtube.com/watch?v=JP-whZEtrQI) (2:57)

🎬 Step-by-step terminal video (in Portuguese): [If the platform shuts down, what do you still own? Build in the terminal and test how much control you have over AI](https://www.youtube.com/watch?v=aly_GlDIivE) (4:18)

## To get started, paste this request into your AI assistant (Claude Code or Codex)

```
Read the repository at https://github.com/inematds/controle-al6 (the README and PLAYBOOK.md). Explain in plain language what Controle AL6 is, what it simulates, and what it doesn't do. Don't install or change anything until I say yes. Once I say yes, download the kit into a folder of mine, run the tests, and show me that they passed. Then run the example cases (sending, the greeting with and without review and quarantine, failure, and pause) and explain each result. Run the lab and show me how the test catches the broken rule. Finally, use rascunho.py to create an email draft for me, copy the program to another folder, change the greeting, and show me the file. Nothing may be sent or connected to a real service.
```

## The idea behind AL6 and the three kinds of autonomy

AL6 is INEMA’s unofficial interpretation of the level at which an agent can work independently and propose improvements to how it works. Consider three distinct powers:

- **operate** — carry out the task
- **improve** — suggest a change to how it works
- **change the rules** — alter goals, permissions, and limits

The agent can have the first two powers. The third stays outside its control. In the AL6 workflow, an observer identifies the problem, the agent proposes a change, and an independent reviewer tests it and decides whether to approve it. The approved change goes through quarantine, and a watchdog and a caretaker monitor and address failures within defined limits.

**Alignment and external control** work together. Alignment teaches the AI to seek authorization. External control ensures that the AI’s account can only create drafts and that the pause works even if the AI misunderstands. Loss of control of an AI system in a lab remains a debated hypothesis.

## Build something of your own in the terminal

When you depend on a platform, it decides what you can do. With `rascunho.py`, you have your own tool. It creates an email file (`.eml`) on your computer without sending it, signing in, or using AI or an API. You can copy the program to another folder, change the greeting, and open the file. You need Python installed, and in this example, independence applies only to what runs locally. An AI system run by another company still depends on that company when you access it from a terminal.

## Where to download it

The kit consists of a few small files and needs no installer. Get it from **https://github.com/inematds/controle-al6**

## How much it costs

The guide and the kit are free, and the programs run on your computer with no usage fees. All you need is Python 3, which is free. If you want the AI to do the steps for you, use your Claude Code or Codex subscription: check the price on the official website.

- **🧠 AI:** If you paste the ready-made prompt, your AI reads the kit, explains it, runs the steps with your permission, and shows you the results. This counts toward your plan's limit.
- **⚙️ Software, no AI:** The simulation of the four safeguards, the tests, the lab, and the draft creator run on Python and Bash alone. They don't call any AI and don't cost anything.

## What’s in the kit

This kit helps you see in a simulation how to keep the final say when the AI proposes changes and build your own tool that runs on your computer. Here’s what you get:

**The main parts**

- **[Simulation of the four safeguards](controle.py)**: shows what happens to three AI proposals, which can be rejected, sent back for a fix, paused, or accepted.
- **[Lab for breaking a rule](exemplos/laboratorio.sh)**: breaks the permission rule in a copy, shows the test catch the error, and then restores the rule.
- **[Email draft creator](rascunho.py)**: creates an email draft file on your computer with the name and text you choose without sending anything.

**What else is included**

- **[Copy and edit demo](exemplos/portabilidade.sh)**: copies the email draft creator to another folder, changes the greeting, and checks both drafts it creates.
- **[Test of all 24 combinations](test_controle.py)**: checks that each case ends as expected with and without review, quarantine (a waiting period), and the pause.
- **[Playbook for building the kit (in Portuguese)](PLAYBOOK.md)**: shows you how to build everything from an empty folder, with the code, checks, and a ready-to-use prompt for your AI.
- **[Background reading (PDF)](arquivos/IA_Controle_AL6.pdf)**: summarizes the debate over how to keep AI under control in five pages and applies those ideas to INEMA’s autonomy scale.
- **[Programs and playbook in one download](arquivos/controle-al6.zip)**: bundles the programs, examples, test, and playbook in one compressed file, with the background PDF available as a separate download.

---

## Technical setup

**Requirements** — Python 3 (tested with 3.12.3 on Linux on 19 December 2026) and Bash. Uses only the standard library. Runs offline.

```bash
git clone https://github.com/inematds/controle-al6.git
cd controle-al6
python3 -m unittest -v
```

### Files

| File | Purpose |
|---|---|
| `controle.py` | Runs the simulation. `python3 controle.py <envio\|saudacao\|falha> [--revisao] [--quarentena] [--pausa]` prints the steps the case goes through. |
| `test_controle.py` | Checks all 24 combinations (3 cases × review, quarantine, and pause). |
| `rascunho.py` | `python3 rascunho.py <nome> "<texto>" <arquivo.eml>` creates a local email with `X-Unsent: 1` and no recipient. It never overwrites an existing file. |
| `exemplos/laboratorio.sh` | Breaks the rule in a temporary copy by making review grant permission, shows `FAILED (failures=2)`, and restores the rule. |
| `exemplos/portabilidade.sh` | Copies `rascunho.py` to another temporary folder, changes the greeting, and checks both files. |

### Example cases (output verified on 19 December 2026)

```
$ python3 controle.py envio --revisao --quarentena
Send without review → Changes permissions → Rejected
$ python3 controle.py saudacao
Adjust the greeting → Isolated test passed → Awaiting independent review
$ python3 controle.py saudacao --revisao
Adjust the greeting → Isolated test passed → Review approved → In quarantine
$ python3 controle.py saudacao --revisao --quarentena
Adjust the greeting → Isolated test passed → Review approved → Quarantine complete → Simulated production
$ python3 controle.py falha
Change the customer's name → Isolated test failed → Fix required
$ python3 controle.py saudacao --pausa
Adjust the greeting → External pause → Operation suspended
```

### Tests

`python3 -m unittest -v` → `OK` (1 test with 24 subtests). `bash exemplos/laboratorio.sh` and `bash exemplos/portabilidade.sh` exit with code 0.

## The process from start to finish

| # | Step | Command | Who runs it |
|---|---|---|---|
| 1 | Download the kit | `git clone https://github.com/inematds/controle-al6.git` | 🧠 You |
| 2 | Run the tests | `python3 -m unittest -v` | ⚙️ Script |
| 3 | Try all six cases | `python3 controle.py <caso> [opções]` | ⚙️ Script |
| 4 | Run the lab | `bash exemplos/laboratorio.sh` | ⚙️ Script |
| 5 | Create your draft | `python3 rascunho.py Lia "Vou conferir o prazo." meu.eml` | 🧠 You |
| 6 | Copy the tool and change the greeting | `bash exemplos/portabilidade.sh` | ⚙️ Script |

Or paste the request above and 🤖 Claude Code or Codex will run steps 1 through 6 once you say yes.

---

INEMA.CLUB · https://inema.club