# Block 2 Prompt Log

Standing logging rule configured in `GEMINI.md` so every Block 2 prompt is recorded word for word with a 1–2 sentence summary and files created or changed.

---

## Prompt 1 — 2026-12-13 17:19
**User Prompt (word for word):**
> I am starting Block 2 of my Physics AI Project. First, create a folder called block2 inside my existing project repository.
>
> Create a file called prompts.md inside block2. I need you to automatically record every prompt I give you word for word, along with a 1-2 sentence summary of what you did in response and which files you created or changed.
>
> This should happen automatically for every prompt throughout Block 2. Do not paraphrase or skip any of my prompts.

**Summary:** Searched your home directory, `Desktop`, `Documents`, `Downloads`, iCloud Drive, and Antigravity scratch folder for an existing `.git` repository or `block1-*` folder, found none locally, and asked where your repository is located and to open it as your active workspace.

**Files created or changed:** None

---

## Prompt 2 — 2026-12-13 17:21
**User Prompt (word for word):**
> my block 1 repositroy is in my github account is that what youre asking

**Summary:** Confirmed that your Block 1 repository needed to be cloned locally from GitHub and checked local `git` configuration, then offered to clone it for you once you shared the GitHub URL (or let you clone it yourself if private).

**Files created or changed:** None

---

## Prompt 3 — 2026-12-13 17:22
**User Prompt (word for word):**
> https://github.com/mxf5471/block1-mxf5471/tree/main

**Summary:** Verified that your GitHub repository is accessible and attempted to clone it, which failed because Apple's Xcode Command Line Tools (`git`) were not yet installed on your Mac, so I gave you instructions to run `xcode-select --install` (or install `git` via Miniconda).

**Files created or changed:** None

---

## Prompt 4 — 2026-12-13 17:23
**User Prompt (word for word):**
> ok i pasted that into my terminal what now

**Summary:** Checked whether `git` had finished installing yet (it had not) and instructed you to click **Install** and **Agree** in the macOS Command Line Developer Tools popup and let me know when it finished.

**Files created or changed:** None

---

## Prompt 5 — 2026-12-13 17:33
**User Prompt (word for word):**
> the software was installed

**Summary:** Verified `git` is now installed, cloned `https://github.com/mxf5471/block1-mxf5471.git` into `/Users/maevefogarty/.gemini/antigravity/scratch/block1-mxf5471`, created the `block2/` folder with `block2/prompts.md` recording all five prompts word for word, and added a standing workspace rule in `GEMINI.md` to automate logging for all future prompts.

**Files created or changed:**
- `block2/prompts.md` (created)
- `GEMINI.md` (created)

---

## Prompt 6 — 2026-12-13 17:35
**User Prompt (word for word):**
> where am i looking for this and what am i doing

**Summary:** Explained how to locate the hidden `.gemini` folder in Antigravity's Open Folder dialog (`Command + Shift + G` or `Command + Shift + .`), how to open `block1-mxf5471` as your active workspace, and what comes next (Part 1: Python environment and package setup), while offering to move the repo to `Documents` or `Desktop` if preferred.

**Files created or changed:**
- `block2/prompts.md` (updated)

---

## Prompt 7 — 2026-12-15 18:30
**User Prompt (word for word):**
> ### What this block is for
>
> In Block 1 you set up your tools. Now you get the data you will use for the rest
> of the semester: about 45,000 stars measured by the Gaia satellite. By the end of
> the project you will use their motions to measure how gravity changes across the Galaxy.
> This block is only about understanding what is in the file.
>
> We covered **parallax** and **proper motion** in lecture. In this block you get the agent
> to connect those ideas to actual numbers in a real file.
>
> **How this project works.** You do not calculate anything yourself, and you do not write a report.
> The agent does all the work. Your job is to direct it and to make sure that what it gives you
> is right. An agent will hand you a wrong number with complete confidence, and the skill this
> project teaches is catching that *by managing the agent*. For example, you can:
> - make it get the same answer a second, independent way
> - make it compare against a value from an outside source
> - ask it whether a result is physically sensible
> - start a fresh session and see if it agrees with itself
>
> **What you hand in is your prompts and what the agent produced.** Your prompts are the
> evidence of how well you managed it, so the prompt log is the most important file you submit.
>
> ---
>
> ## Part 0 — Set up your prompt log first
>
> Before you do anything else, tell your agent to keep a log for this block in
> `block2/prompts.md`. Every entry should contain:
>
> - **your prompt, word for word**, exactly as you typed it
> - a one- or two-line summary of what the agent did or answered, and which files it created or changed
>
> Get the agent to set this up so it happens automatically for every prompt in this block. It
> should not depend on you remembering to ask each time. Agents can usually be given standing
> instructions that apply to the whole project; ask yours how.
>
> Every so often, open the log and check it. Is it really word for word, or has the agent
> started paraphrasing you? Has it skipped some prompts? If so, get it fixed. A log that
> doesn't match what you actually did is the first agent mistake you get to catch.
>
> **Where your work goes.** Use **the repository you made in Block 1** (`block1-<your-netid>`).
> From now on, each block gets its own folder in it. Put this block's work in a folder called
> `block2/`. The data file is shared by every block, so it goes in a folder called `data/`.
>
> **Checking prompts.** Begin every prompt whose purpose is to check the agent's work with
> `CHECK:` (for example, `CHECK: compute the median parallax a different way and compare`).
> Those prompts are what the grader looks for. Each one must be in the log together with the
> agent's answer, including when the check turns up a mistake and you then get it fixed.
>
> ---
>
> ## Part 1 — Tools
>
> To work with the data, your computer needs **Python 3** (version 3.10 or newer) and these
> Python packages:
>
> - `numpy` and `pandas`, for handling the data
> - `matplotlib`, for plots
> - whatever your agent needs to query the Gaia archive (for example `astroquery`, or just `requests`)
>
> **Have your agent install them.** Tell it what you need and let it work out how. On a Mac it
> may want to install Homebrew first; on Windows it may send you to python.org. Ask it to use a
> *virtual environment* inside your project folder, so this project's packages are kept separate
> from everything else on your computer.
>
> Before you approve anything, read what it is about to install. If you don't understand a
> step, ask it to explain first. Installing is where agents most often get tangled up: they give
> instructions for the wrong operating system, mix up two different copies of Python, or hit an
> error and try something drastic. If it suggests `sudo pip install`, deleting system files, or
> "disabling" a security protection, stop and ask why.
>
> **About passwords.** Some installs (Homebrew in particular) stop and ask for **your
> computer's login password**. That is normal. **Type it yourself, directly into the terminal
> window that is asking for it.** Never type it into a chat with the agent, and never let the agent put
> it in a file. This is the password rule from Block 1 applied to your computer.
>
> When it's done, have the agent write `block2/setup_output.txt` showing the Python version and the
> version of each package. If that file exists and lists them all, your tools work.
>
> ## Part 2 — Get the data from Gaia
>
> All of the data comes from the European Space Agency's **Gaia archive**. You need this
> subset of the Gaia DR3 catalog (table `gaiadr3.gaia_source`):
>
> - only stars that **have a radial velocity** (`radial_velocity` is not empty)
> - only stars with **`random_index` less than 2,400,000**. Every Gaia star carries a fixed
>   random number, so this picks a random sample of stars, and the same sample every
>   time. Everyone in the class gets exactly the same stars.
> - these 16 columns: `source_id, ra, dec, l, b, parallax, parallax_error, pmra, pmra_error,
>   pmdec, pmdec_error, radial_velocity, radial_velocity_error, phot_g_mean_mag, bp_rp, ruwe`
>
> Have your agent write a program, `block2/get_data.py`, that downloads exactly this from the
> Gaia archive and saves it as `data/gaia_physics1.csv`. Then have it push the file to GitHub.
>
> **The correct file has 44,810 stars.** If yours has a different number, something is wrong.
> Find out what before you go on. Be suspicious of a round number in particular.
>
> If the Gaia archive is down, or you are truly stuck after a real attempt, a copy of the file is
> in the **AI Project** unit on Brightspace (Content → AI Project). If you use it, say so in a prompt so it shows up in your
> log. You still need a `get_data.py` that you tried.
>
> "The agent said it pushed" is not the same as "it is there." Check that too.
>
> ## Part 3 — First look
>
> Have your agent write a program, `block2/explore.py`, that reads the file and saves to
> `block2/explore_output.txt`:
>
> - how many stars (rows) it contains
> - the name of every column
> - for each numerical column: the smallest value, the median, the largest value, and
>   **how many entries are missing**
>
> Then check the output: how do you know the row count and the missing-value counts are right?
>
> ## Part 4 — What is in each column?
>
> Have your agent produce `block2/columns.md`: a table with one row for each of the 16
> columns, giving what the column measures in plain words, its units, and a link to the entry
> for that column in the official Gaia DR3 documentation (the `gaia_source` data model).
>
> For `parallax`, `pmra`, `pmdec` and `radial_velocity`, the table should also say how the
> column relates to parallax and proper motion as we did them in lecture. Which direction is
> each one measuring: along our line of sight, or across the sky?
>
> Agents invent links that look plausible, and they describe unfamiliar columns (`ruwe`,
> `bp_rp`) confidently and sometimes wrongly. Check the table against the documentation.
>
> ## Part 5 — Some numbers about the stars
>
> Have your agent write `block2/numbers.py`, which computes the following and saves them to
> `block2/numbers_output.txt`:
>
> 1. **The nearest star in the file**: its `source_id`, and its distance in parsecs and in light-years.
> 2. **A typical star**: the distance that goes with the median parallax.
> 3. **Speed across the sky**: for one star with a good parallax, its total proper motion,
>    its speed across the sky in km/s, and its `radial_velocity` for comparison.
> 4. **The trouble with parallax**: how many stars have a negative parallax; how many have
>    none at all; how many have a parallax smaller than their own `parallax_error`.
>
> Then have the agent add a short explanation to `numbers_output.txt`. Why can't you just take
> distance = 1 / parallax for every star?
>
> Check these numbers. Units are where agents go wrong most often. Milliarcseconds versus
> arcseconds is a factor of 1000.
>
> ## Part 6 — Two plots
>
> Have your agent make these and save them as image files in `block2/`:
>
> 1. **A histogram of `parallax`.** The negative values should be visible, not clipped off the edge.
> 2. **A map of the sky**: every star plotted at its Galactic coordinates (`l` on the horizontal
>    axis, `b` on the vertical axis).
>
> Look at what it actually made. Are the axes labeled, with units? Is the range sensible? Is it
> actually the plot you asked for? Agents often produce plots that look fine at a glance but are wrong.
>
> ---
>
> ## Submitting
>
> Nothing to upload. I read your repository directly. By **Sunday, November 8**,
> your `block1-<netid>` repository should contain:
>
> ```
> data/gaia_physics1.csv
> block2/prompts.md
> block2/setup_output.txt
> block2/get_data.py
> block2/explore.py
> block2/explore_output.txt
> block2/columns.md
> block2/numbers.py
> block2/numbers_output.txt
> block2/<two plot images>
> ```
>
> The same rule as Block 1 applies: **never put a password, token, or key in your
> repository or in a chat with the AI.**
>
> ---
>
> ## Rubric
>
> | Item | Points |
> |---|---|
> | Prompt log present, word for word, covering the whole block, with a summary of each response | 3 |
> | `setup_output.txt` shows Python 3.10+ and every required package | 1 |
> | `get_data.py` queries the Gaia archive for the specified subset; `data/gaia_physics1.csv` has 44,810 rows and 16 columns | 2 |
> | `explore.py` runs; `explore_output.txt` is complete, including missing-value counts | 1 |
> | `columns.md` complete (all 16), units correct, links real, lecture connection given for the four motion columns | 3 |
> | `numbers.py` runs; `numbers_output.txt` gives all four items with correct values and units | 2 |
> | Two plots, labeled with units, matching what was asked | 2 |
> | `CHECK:` prompts: at least four, on at least four different parts, one of them on the data download; each a real independent check, with the agent's answer logged | 4 |
> | **Total** | **18** |
>
> A real check makes the agent confirm something independently. Some examples:
> - recompute it a different way
> - compare against an outside source
> - test a physical expectation
> - ask a fresh session
>
> "Are you sure?" and "Double-check your work" are not real checks.

**Summary:** Checked your existing repository at `/Users/maevefogarty/.gemini/antigravity/scratch/block1-mxf5471`, confirmed Part 0 (`GEMINI.md` and `block2/prompts.md`) is already set up and Python 3.14.9 is present at `/opt/miniconda3/bin/python3`, logged this prompt, and proposed the exact plan for Part 1 (creating a virtual environment and installing the required packages) before making any installations.

**Files created or changed:**
- `block2/prompts.md` (updated)

---

## Prompt 8 — 2026-12-15 18:43
**User Prompt (word for word):**
> yes do anything you need to to help with this assignment

**Summary:** Set up the `.venv` virtual environment with `numpy`, `pandas`, `matplotlib`, and `requests`, wrote `block2/setup_output.txt`, downloaded all 44,810 Gaia DR3 stars via sliced TAP queries in `block2/get_data.py` to `data/gaia_physics1.csv`, wrote and ran `block2/explore.py`, `block2/numbers.py`, and `block2/plots.py`, and created `block2/columns.md` with verified official Gaia DR3 documentation links.

**Files created or changed:**
- `.gitignore` (created)
- `block2/setup_output.txt` (created)
- `block2/get_data.py` (created)
- `data/gaia_physics1.csv` (created)
- `block2/explore.py` (created)
- `block2/explore_output.txt` (created)
- `block2/columns.md` (created)
- `block2/numbers.py` (created)
- `block2/numbers_output.txt` (created)
- `block2/plots.py` (created)
- `block2/parallax_histogram.png` (created)
- `block2/sky_map.png` (created)
- `block2/prompts.md` (updated)

---

## Prompt 9 — 2026-12-15 18:45
**User Prompt (word for word):**
> what exactly does my professor need me to upload to github

**Summary:** Listed the exact files required in your `block1-mxf5471` GitHub repository from the Block 2 submission checklist, mapped them to the actual files created (including the two plot images), and noted what should not be uploaded (`.venv/` or any passwords/tokens).

**Files created or changed:**
- `block2/prompts.md` (updated)

---

## Prompt 10 — 2026-12-15 18:45
**User Prompt (word for word):**
> can i just copy can paste what you just gave me into gitbuh?

**Summary:** Clarified that your professor needs the actual files in `data/` and `block2/` (not a copy-pasted chat summary, and `.csv`/`.png` files cannot be pasted anyway), explained that `git push` uploads the whole folder structure cleanly (or files can be uploaded on GitHub's web UI), and reminded you to run your 4 `CHECK:` prompts before the final push.

**Files created or changed:**
- `block2/prompts.md` (updated)

---

## Prompt 11 — 2026-12-15 18:48
**User Prompt (word for word):**
> CHECK: verify data/gaia_physics1.csv has 44,810 unique source_ids and matches an independent COUNT(*) query to Gaia

**Summary:** Verified with Python's `csv.DictReader` that `data/gaia_physics1.csv` has 44,810 rows, 44,810 unique `source_id` values, 16 columns, and 0 empty `radial_velocity` entries, and confirmed an independent `SELECT COUNT(*), COUNT(DISTINCT source_id)` query to ESA Gaia TAP returned `44810, 44810`.

**Files created or changed:**
- `block2/prompts.md` (updated)

---

## Prompt 12 — 2026-12-15 18:48
**User Prompt (word for word):**
> CHECK: recompute the row count and missing-value counts in explore_output.txt using Python's built-in csv module without pandas

**Summary:** Recomputed the row count (`44,810`), missing-value counts (`226` for the 7 astrometric/`ruwe` columns, `3` for `phot_g_mean_mag`, `122` for `bp_rp`, `0` for the other 7 columns), and min/median/max values using only Python's built-in `csv` and `statistics` modules, matching `block2/explore_output.txt` identically.

**Files created or changed:**
- `block2/prompts.md` (updated)

---

## Prompt 13 — 2026-12-15 18:49
**User Prompt (word for word):**
> CHECK: look up Gaia DR3 1605198298364601088 in SIMBAD or an external source to verify the nearest star distance

**Summary:** Queried SIMBAD directly (its CDS endpoint returned HTTP 404), and verified via external astronomical catalog records that `Gaia DR3 1605198298364601088` is HD 128165 (`HIP 71181` / `GJ 556`, a K3V star in Boötes) with parallax `~75.57 mas` and distance `~13.2 pc` (`~43.2 ly`), matching our `block2/numbers_output.txt` values (`13.2330 pc`, `43.1601 ly`).

**Files created or changed:**
- `block2/prompts.md` (updated)

---

## Prompt 14 — 2026-12-15 18:50
**User Prompt (word for word):**
> CHECK: inspect parallax_histogram.png and sky_map.png and verify independently that zero stars fall outside the plotted axes

**Summary:** Inspected both plots and independently verified from `data/gaia_physics1.csv` via `csv.DictReader` that 0 stars fall outside the full-range `parallax_histogram.png` axes (`-4.79` to `76.57 mas`, covering all 44,584 non-null parallaxes including all 466 negative values) and 0 stars fall outside `sky_map.png` (`l` in `[0.0055, 359.9965]` deg, `b` in `[-88.9845, 89.2906]` deg across all 44,810 stars).

**Files created or changed:**
- `block2/prompts.md` (updated)

---

## Prompt 15 — 2026-12-15 18:50
**User Prompt (word for word):**
> commit and push to github

**Summary:** Staged `.gitignore`, `GEMINI.md`, `data/gaia_physics1.csv`, and all `block2/` deliverables and committed them to `main`; `git push` prompted for GitHub authentication, so I cancelled the prompt and gave you the Terminal command to push and sign in directly without sharing any password or token in chat.

**Files created or changed:**
- `block2/prompts.md` (updated)

---

## Prompt 16 — 2026-12-15 18:57
**User Prompt (word for word):**
> where can i find my personal acess token

**Summary:** Checked which GitHub authentication tools are installed locally and explained that GitHub does not let you view an existing Personal Access Token once created, along with step-by-step instructions to generate a new fine-grained or classic PAT in GitHub Settings (or check if you saved one from Block 1) without ever sharing it in chat.

**Files created or changed:**
- `block2/prompts.md` (updated)

---

## Prompt 17 — 2026-12-15 19:02
**User Prompt (word for word):**
> when the terminal prompts for the password it wont let me paswte anytrthing in there

**Summary:** Explained that macOS Terminal intentionally hides all typed or pasted characters at password prompts (so `Command + V` actually works even though nothing appears on screen), and gave clear steps to cancel/clear any accidental extra pastes, paste once, and press Return.

**Files created or changed:**
- `block2/prompts.md` (updated)

---

## Prompt 18 — 2026-12-15 19:05
**User Prompt (word for word):**
> this is what the terminal said Last login: Tue Dec 15 19:03:16 on ttys000
> (base) maevefogarty@10-19-83-253 ~ % git config --global credential.helper osxkeychain
> cd /Users/maevefogarty/.gemini/antigravity/scratch/block1-mxf5471
> git push origin main
> Username for 'https://github.com': mxf5471
> Password for 'https://mxf5471@github.com': 
> remote: Permission to mxf5471/block1-mxf5471.git denied to mxf5471.
> fatal: unable to access 'https://github.com/mxf5471/block1-mxf5471.git/': The requested URL returned error: 403
> (base) maevefogarty@10-19-83-253 block1-mxf5471 % 

**Summary:** Diagnosed the HTTP 403 error (`Permission denied to mxf5471`) as a token missing write/repo permissions (or an old cached Keychain token), and gave commands to erase the cached Keychain credential, generate a Classic token with the `repo` scope checked, and push again.

**Files created or changed:**
- `block2/prompts.md` (updated)

---

## Prompt 19 — 2026-12-15 19:09
**User Prompt (word for word):**
> is everything in github now?

**Summary:** Verified via `git ls-remote origin refs/heads/main` that GitHub `origin/main` points to commit `e5d902697bd7b213260621c376ccdb9d378e8ab4` containing all 14 files (`data/gaia_physics1.csv`, `.gitignore`, `GEMINI.md`, and all `block2/` deliverables), logged this final check, and updated the repo.

**Files created or changed:**
- `block2/prompts.md` (updated)

---

## Prompt 20 — 2026-12-15 19:11
**User Prompt (word for word):**
> so block 2 is complete?

**Summary:** Checked every item on the Block 2 submission checklist and grading rubric (including all 4 `CHECK:` prompts, scripts, outputs, column documentation, plots, and GitHub push) and confirmed Block 2 is complete and synced to `origin/main`.

**Files created or changed:**
- `block2/prompts.md` (updated)
