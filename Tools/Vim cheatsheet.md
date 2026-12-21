---
tags: [tools, vim]
aliases: [vim, vi]
---
# ⌨️ Vim cheatsheet

> [!abstract] The one idea that makes vim click
> Commands are sentences: **verb + (count) + noun**.
> `d` (delete) + `w` (word) = `dw`. `c` (change) + `i"` (inside quotes) = `ci"`. `y` (copy) + `ap` (a paragraph) = `yap`.
> Learn a few verbs and a few nouns, and they combine into hundreds of commands.

## 🚀 Start here: build muscle memory

> [!tip] How to practise
> Learn **one level at a time**. Use only these keys until they feel automatic (usually 2–3 days), then move to the next level. Tick a box when you no longer have to think about it.

### Level 1: survive

- [ ] `i`: start typing
- [ ] `Esc`: stop typing (back to Normal mode)
- [ ] `:w` save, `:q` quit, `:wq` both, `:q!` quit without saving
- [ ] `h` `j` `k` `l`: move (left, down, up, right). Leave the arrow keys alone
- [ ] `u`: undo

### Level 2: edit without Insert mode

- [ ] `x`: delete a character
- [ ] `dd`: delete a line
- [ ] `yy` then `p`: copy a line and paste it below
- [ ] `o` / `O`: new line below / above, and start typing
- [ ] `A`: jump to the end of the line and start typing

### Level 3: move faster

- [ ] `w` / `b`: next word / previous word
- [ ] `0` / `$`: start / end of line
- [ ] `gg` / `G`: top / bottom of file
- [ ] `/text` then `n`: search and jump to the next match

### Level 4: verb + noun

- [ ] `ciw`: change the word under the cursor
- [ ] `ci"`: change the text inside quotes
- [ ] `dw` / `d$`: delete a word / to the end of the line
- [ ] `.`: repeat your last change

### Level 5: YAML everyday

- [ ] `>>` / `<<`: indent / unindent a line
- [ ] `V` + `j` + `>`: indent several lines
- [ ] `Ctrl+v`, select lines, `I# `, `Esc`: comment out a block

> [!example] Daily 5-minute drill
> 1. `kubectl run nginx --image=nginx --dry-run=client -o yaml > drill.yaml`
> 2. `vim drill.yaml`
> 3. Using only the levels you've reached: change `nginx` to `redis` everywhere it appears, add a label `tier: frontend`, delete the `resources: {}` line, then save and quit.
> 4. `rm drill.yaml` and repeat tomorrow.

## Modes

| Mode | Get in | What it's for |
|---|---|---|
| **Normal** | `Esc` (or `Ctrl+[`) | Moving and editing. You should spend most of your time here |
| **Insert** | `i` `a` `o` … | Typing text |
| **Visual** | `v` (chars) `V` (lines) `Ctrl+v` (block) | Selecting |
| **Command** | `:` | Saving, quitting, search and replace |

> [!tip] Get unstuck
> Press `Esc` twice. You're back in Normal mode, whatever happened.

## Save and quit

| Keys | Does |
|---|---|
| `:w` | Save |
| `:q` | Quit |
| `:wq` or `ZZ` | Save and quit |
| `:q!` or `ZQ` | Quit without saving |
| `:e!` | Throw away changes and reload the file |

## Moving

| Keys | Moves to |
|---|---|
| `h` `j` `k` `l` | Left, down, up, right |
| `w` / `b` / `e` | Next word / back a word / end of word |
| `0` / `^` / `$` | Start of line / first character / end of line |
| `gg` / `G` | Top / bottom of file |
| `42G` or `:42` | Line 42 |
| `Ctrl+d` / `Ctrl+u` | Half a page down / up |
| `%` | Matching bracket |
| `f:` / `t:` | Onto / just before the next `:` on the line (`;` repeats) |
| `{` / `}` | Previous / next blank line (paragraph) |
| `` `` `` | Back to where you were before the last jump |

> [!tip] Use counts
> `5j` moves 5 lines down. With `relativenumber` on, the line numbers tell you the count.

## Entering Insert mode

| Keys | Starts typing |
|---|---|
| `i` / `a` | Before / after the cursor |
| `I` / `A` | Start / end of the line |
| `o` / `O` | On a new line below / above |
| `ciw` | After deleting the word under the cursor |
| `C` | After deleting to the end of the line |

## Verbs and nouns

**Verbs:** `d` delete, `c` change (delete + insert), `y` yank (copy), `>` indent, `<` unindent, `=` auto-indent, `gU` / `gu` uppercase / lowercase.

**Nouns:** `w` word, `$` to end of line, `j` this line and the next, `ip` paragraph, `i"` inside quotes, `i(` inside brackets, `it` inside an HTML tag.

`i` means *inside*, `a` means *around* (including the quotes or brackets).

| Command | Does |
|---|---|
| `dd` / `cc` / `yy` | Delete / change / copy the whole line (double the verb = whole line) |
| `dw` | Delete to the next word |
| `diw` | Delete the word under the cursor |
| `ci"` | Change the text inside the quotes |
| `da(` | Delete the brackets and what's inside |
| `d$` or `D` | Delete to the end of the line |
| `yap` | Copy the paragraph |
| `>ip` | Indent the paragraph |
| `x` | Delete one character |
| `r` + char | Replace one character |
| `J` | Join the next line onto this one |

## Copy and paste

| Keys | Does |
|---|---|
| `p` / `P` | Paste after / before the cursor |
| `"+y` / `"+p` | Copy to / paste from the macOS clipboard (automatic with `clipboard=unnamed`) |
| `:set paste` → paste → `:set nopaste` | Paste from the terminal without vim re-indenting everything |

> [!warning] Pasting YAML from a browser
> If pasted YAML gets a staircase of extra indentation, undo with `u` and paste again with `:set paste` on. Many terminals handle this automatically now, but not all.

## Undo and repeat

| Keys | Does |
|---|---|
| `u` | Undo |
| `Ctrl+r` | Redo |
| `.` | **Repeat the last change.** The most useful key in vim |

> [!example] The `.` trick
> Change one word with `ciwnew<Esc>`, jump to the next one with `n` (after a search) and press `.` to make the same change again.

## Search and replace

| Keys | Does |
|---|---|
| `/text` | Search forward (`?text` searches backward) |
| `n` / `N` | Next / previous match |
| `*` | Search for the word under the cursor |
| `:%s/old/new/g` | Replace everywhere in the file |
| `:%s/old/new/gc` | Same, but ask each time |
| `:noh` | Clear the search highlight |

## Visual mode

| Keys | Does |
|---|---|
| `v` + move | Select characters, then `d` / `y` / `c` / `>` |
| `V` + move | Select whole lines |
| `Ctrl+v` + move | Select a block (a column) |
| `Ctrl+v`, select lines, `I# ` `Esc` | Comment out several lines at once |
| `gv` | Select the last selection again |

## YAML and Kubernetes tips

| Keys | Does |
|---|---|
| `>>` / `<<` | Indent / unindent the line by one level (2 spaces in YAML) |
| `V` + `jjj` + `>` | Indent several lines |
| `5>>` | Indent 5 lines |
| `=ip` | Fix indentation of the block (less reliable for YAML) |
| `za` | Fold / unfold the block under the cursor (with `foldmethod=indent`) |
| `zR` / `zM` | Open / close all folds |
| `:!kubectl apply -f %` | Run kubectl on the file you're editing (`%` = this file) |

> [!tip] Start from a generated file
> `kubectl run nginx --image=nginx --dry-run=client -o yaml > pod.yaml`, then `vim pod.yaml`. Editing beats typing YAML from scratch.

## Windows, buffers and files

| Keys | Does |
|---|---|
| `:e file` | Open a file |
| `:sp file` / `:vsp file` | Open in a horizontal / vertical split |
| `Ctrl+w` + `h` `j` `k` `l` | Move between splits |
| `:ls` / `:b 2` | List open files / switch to file 2 |
| `:Ex` | Browse files in the current folder |
| `:term` | Open a terminal inside vim |

## Marks and macros

| Keys | Does |
|---|---|
| `ma` / `` `a `` | Set mark `a` / jump back to it |
| `qa` … `q` | Record a macro into `a` |
| `@a` / `@@` | Play macro `a` / play the last macro again |
| `10@a` | Play it 10 times |

## Practice

- [ ] Run `vimtutor` in the terminal (about 30 minutes). It's the best way to start.
- [ ] Spend a day using `w` `b` `e` `f` instead of the arrow keys.
- [ ] Use `ci"`, `diw` and `.` every time you edit YAML this week.
