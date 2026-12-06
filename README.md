
## Folder Structure
```
moxshell/
├── main.py            # startup: logo, then the read → run → print loop
├── shell/
│   ├── parser.py      # split input into words, quotes, |, >, >>
│   ├── vfs.py         # virtual filesystem (tree of dicts)
│   ├── registry.py    # command name → function
│   └── commands/
│       ├── files.py   # ls, cd, mkdir, touch, cat, rm, mv, cp, tree
│       ├── system.py  # help, clear, echo, date, history, whoami
│       ├── download.py
│       ├── moxyai.py
│       └── mozkit.py  # logo + `mozkit list / run` using the real TOML packs
└── packs/             # se.toml, gameDev.toml copied from mozkit

```