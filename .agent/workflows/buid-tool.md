---
description: Idea → Spec → Prompt → Generate → Review → Iterate → Integrate → Build EXE
---


# 🧭 Overall Workflow

> Idea → Spec → Prompt → Generate → Review → Iterate → Integrate → Build EXE

---

# 1️⃣ Define your scope (10–15 minutes)

Before touching the agent, write short answers to:

* What is the product?

  * Desktop app for Excel-driven web testing
* Core features (v1):

  * Select Excel file
  * Run tests
  * Show results (pass/fail, logs, screenshots)
* Tech choices:

  * Python, PySide6, Playwright, PyInstaller
* Nice-to-have later:

  * History, export report, video capture, etc.

💡 Keep v1 small. Agents work best with **clear, limited scope**.

---

# 2️⃣ Design a simple architecture (high level)

You don’t need UML. Just this:

```
UI (PySide6)
   |
Core Runner (Python)
   |
Excel Parser → Test Steps
   |
Playwright/Selenium
   |
Results (JSON + screenshots)
   |
UI shows results
```

This becomes part of your prompt.

---

# 3️⃣ Write the “master prompt” for Antigravity

This is the **big instruction** (like the one I gave you earlier). It should include:

* Role: “You are a senior Python automation engineer…”
* Tech stack
* Features
* Architecture
* Deliverables
* Code quality rules

You run this **once** to generate the initial project.

---

# 4️⃣ Let Antigravity generate v0

Tell the agent to:

* Generate:

  * Folder structure
  * Main UI
  * Core runner
  * Excel parser
  * Simple automation wrapper
* Don’t worry if:

  * UI is ugly
  * Some parts are stub/mock
  * Features are minimal

Goal: **Get something that runs**.

---

# 5️⃣ Review & run locally

You (the human) do:

* Create venv
* Install deps
* Run the app
* Note:

  * What works?
  * What’s broken?
  * What’s missing?
  * What’s ugly but acceptable?

Write a **short bug/feature list**.

---

# 6️⃣ Iterate with small, focused prompts

Now you switch to **surgical prompts**, for example:

* “Refactor the test runner to support step types: click, type, wait, assert”
* “Fix the UI freeze by moving execution to a worker thread”
* “Add screenshot capture on failure”
* “Add a result detail panel in the UI”
* “Improve Excel parsing with validation and error messages”

⚠️ Rule:
**One prompt = one clear change**

Don’t ask for 10 things at once anymore.

---

# 7️⃣ Lock the MVP

When you have:

* ✅ Can load Excel
* ✅ Can run tests
* ✅ Can see pass/fail
* ✅ Can see logs/screenshots
* ✅ UI doesn’t freeze

→ That’s your **v1 MVP** 🎉

Now you can:

* Clean code
* Improve UI
* Add features (history, export, etc.)

---

# 8️⃣ Ask Antigravity to help with packaging

Prompt like:

> “Generate PyInstaller config and instructions to package this project into a Windows .exe, including Playwright browsers.”

Test:

* Build EXE
* Run on clean machine
* Fix missing files / paths

---

# 9️⃣ Long-term workflow (how pros use agents)

You repeat this loop:

```
Idea → Small Prompt → Generate → Review → Fix → Commit → Repeat
```

And use the agent as:

* 👨‍💻 Junior dev that writes code fast
* 🛠️ Refactor assistant
* 📚 Docs generator
* 🐛 Bug-fix helper

---

# 🧠 Golden rules when using Antigravity

* Be **specific**
* Keep tasks **small**
* Always **run & verify** yourself
* Don’t trust blindly — treat it like a fast junior dev
* Iterate, don’t one-shot
