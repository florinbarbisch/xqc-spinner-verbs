# xQc spinner verbs for Claude Code

Claude Code shows a random verb while it works. This replaces them with 21 things xQc said while prompting his AI agents on stream. Every verb links to the moment he said it.

![Demo of the spinner cycling through the verbs](assets/demo.gif)

## Install

Paste this into Claude Code:

```text
Add the spinnerVerbs block from https://raw.githubusercontent.com/florinbarbisch/xqc-spinner-verbs/main/spinner-verbs.json to my ~/.claude/settings.json. Keep all my other settings.
```

Or copy the block into `~/.claude/settings.json` yourself:

```json
{
  "spinnerVerbs": {
    "mode": "replace",
    "verbs": [
      "Megacooking",
      "Hypercooking",
      "Swarming that bitch",
      "Mass swarming",
      "Mega swarming",
      "Swarming times 10",
      "Zerging",
      "Macrotasking",
      "Visualizationing",
      "Token smashing",
      "Melting water",
      "Draining the local pond",
      "Not pinching for pennies",
      "Locking it in",
      "Going wild",
      "Full sending",
      "Hallucinating",
      "Hiring more employees",
      "Stealing their workers",
      "Repopulating the workstations",
      "Working overtime"
    ]
  }
}
```

Restart Claude Code if the new verbs don't show up. To keep the built-in verbs as well, change `"replace"` to `"append"`. To uninstall, delete the block.

## Sources

| Verb | What he said | Timestamp | Wording |
|---|---|---|---|
| **Megacooking** | "start mega cooking on some cars" | [6:54](https://www.youtube.com/watch?v=cDvkGrQkSs4&t=414s) | as said |
| **Hypercooking** | "hyper cook this, swarm this" | [41:16](https://www.youtube.com/watch?v=TX7pBc03TPs&t=2476s) | changed |
| **Swarming that bitch** | "swarm this bitch" | [0:36](https://www.youtube.com/watch?v=cDvkGrQkSs4&t=36s) | changed |
| **Mass swarming** | "start mass swarming other chats" | [6:46](https://www.youtube.com/watch?v=cDvkGrQkSs4&t=406s) | as said |
| **Mega swarming** | "I need you to start mega swarming" | [46:38](https://www.youtube.com/watch?v=qWOUpSXS63Y&t=2798s) | as said |
| **Swarming times 10** | "you are doing uh swarming times 10" | [13:51](https://www.youtube.com/watch?v=sK_0avt6bOQ&t=831s) | as said |
| **Zerging** | "I want to work with zerging" | [13:44](https://www.youtube.com/watch?v=sK_0avt6bOQ&t=824s) | as said |
| **Macrotasking** | "open up a bunch of sub agents and start macrotasking" | [6:17](https://www.youtube.com/watch?v=cDvkGrQkSs4&t=377s) | as said |
| **Visualizationing** | "work on visualizationing our work" | [28:49](https://www.youtube.com/watch?v=6PB11HC_pzA&t=1729s) | as said |
| **Token smashing** | "I mean business on token smashing" | [14:06](https://www.youtube.com/watch?v=sK_0avt6bOQ&t=846s) | as said |
| **Melting water** | "you're melting water as we speak" | [29:01](https://www.youtube.com/watch?v=6PB11HC_pzA&t=1741s) | as said |
| **Draining the local pond** | "we're draining the local pond" | [2:39](https://www.youtube.com/watch?v=cDvkGrQkSs4&t=159s) | as said |
| **Not pinching for pennies** | "I'm not fucking pinching for pennies on my tokens" | [8:07](https://www.youtube.com/watch?v=cDvkGrQkSs4&t=487s) | as said |
| **Locking it in** | "you need to lock it in" | [29:02](https://www.youtube.com/watch?v=70QWf607Aig&t=1742s) | changed |
| **Going wild** | "go wild on all concepts" | [23:32](https://www.youtube.com/watch?v=70QWf607Aig&t=1412s) | changed |
| **Full sending** | "just full send, swarm" | [7:36:56](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=27416s) | changed |
| **Hallucinating** | "hallucinate, and have some fun for once" | [7:36:59](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=27419s) | changed |
| **Hiring more employees** | "start importing and hiring more employees from Astra" | [50:06](https://www.youtube.com/watch?v=qWOUpSXS63Y&t=3006s) | as said |
| **Stealing their workers** | "go to Astra, steal their workers" | [50:13](https://www.youtube.com/watch?v=qWOUpSXS63Y&t=3013s) | changed |
| **Repopulating the workstations** | "I want you to repopulate the workstations" | [19:52](https://www.youtube.com/watch?v=XFAKrSj0Ypk&t=1192s) | changed |
| **Working overtime** | "I want to see the agents working overtime" | [3:49:02](https://www.youtube.com/watch?v=TX7pBc03TPs&t=13742s) | as said |

![All 21 verbs](assets/verbs.png)

## How the list was made

The quotes come from the YouTube auto-captions of 20 videos of xQc coding with AI. A verb made the list if he said it while talking to his agents, not while chatting with viewers.

- 13 verbs are worded as he said them. The other 8 change the ending or a word, such as "lock it in" to "Locking it in".
- Auto-captions contain mistakes, bleep swear words and don't name the speaker. I listened with a local speech-to-text model only for the quotes with swear words.
- Filler words are trimmed from some quotes.

If a quote or timestamp is wrong, open an issue.

## About the visuals

The demo is scripted. `tools/render_demo.py` draws it with the layout, colors and timing of a real Claude Code 2.1.350 session, inside a macOS-style window. It leaves out parts of the interface to keep the focus on the verbs.

- The first prompt is a line he used on his agents: ["get everybody back to work before I get really mad"](https://www.youtube.com/watch?v=hchAxhGURCY&t=326s).
- The second prompt is from another stream: ["install or run git, whatever the fuck git is"](https://www.youtube.com/watch?v=XFAKrSj0Ypk&t=1210s).
- The token counter runs at 285 tokens per second, the reported top speed of Opus 5.5 in fast mode.
- The real spinner keeps one verb per prompt. The demo changes it every 1.8 seconds.

To rebuild the visuals on Windows with `uv` and `ffmpeg`:

```bash
uv run --no-project --with pillow tools/render_demo.py
uv run --no-project --with pillow tools/render_poster.py
```

This fan project is not affiliated with xQc or Anthropic.

## License

[MIT](LICENSE). The quotes belong to xQc.
