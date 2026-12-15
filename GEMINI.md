# Project Instructions — PHYS-UA 91 Physics AI Project (Block 2)

## Automatic Prompt Logging (`block2/prompts.md`)
For **every** user prompt in Block 2 (including `CHECK:` prompts and any follow-up questions), automatically append a new entry to `block2/prompts.md` before finishing your response. Never skip a prompt and never paraphrase or clean up the user's wording.

Each entry in `block2/prompts.md` must include:
1. **User Prompt (word for word):** The exact text the user typed, preserving spelling, punctuation, capitalization, and line breaks.
2. **Summary:** A 1–2 sentence summary of what you did or answered in response (including answers to `CHECK:` prompts, even when a check uncovers an error that you fix).
3. **Files created or changed:** Exact relative file paths created or modified in that turn, or `None` if no files were created or changed.

## Project Security Rule
Never ask for, store, or write any password, API key, or access token into any repository file or chat message.
