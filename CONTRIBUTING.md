# Contributing to this fork

This is an independent development fork of Monika After Story. Report fork-specific bugs and suggestions in [the fork's Issues](https://github.com/Flandre-Scarlet-the-best/MonikaModDev-Ru/issues). Submit changes through a pull request to this repository's `personal/stable`, never to the mirror `master`. Follow [GIT-WORKFLOW.md](GIT-WORKFLOW.md), [STYLE.md](STYLE.md), [TESTING.md](TESTING.md) and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). The upstream Wiki is a technical reference, not the contribution workflow of this fork.

## Adding content
The following important `.rpy` files are in `Monika After Story/game/`.

- **script-ch30.rpy**: Main flow for MAS. This is where idle happens.
- **script-topics.rpy**: All **random** and **pool** topics used by Monika are written here. You can add your own dialogue by checking the information below!
- **script-greetings.rpy**: Add lines for Monika to greet you when loading the game.
- **script-farewells.rpy**: Add lines for Monika to say to you when closing the game.
- **script-moods.rpy**: Tell Monika that you're in _a mood_.
- **script-stories.rpy**: Add stories for Monika to tell you.
- **script-compliments.rpy**: Add compliments you can say to Monika.
- **script-apologies.rpy**: Add things to apologize for.

To add dialogue to the space room, use `script-topics.rpy` and the following example. Choose a unique event label; do not add the example itself to the game.

Example new dialogue code block:
```renpy
init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="monika_example", # event label (MUST BE UNIQUE)
            category=["example", "topic"], # list of categories this topic belongs in (These are automatically capitalized)
            prompt="Example Topic", # button text
            random=True, # True if this topic should appear randomly
            pool=True # True if this topic should appear in "Ask a Question" both are not required, only the one you need
        )
    )

label monika_example:
    m 3eua "This is an example topic."
    m 2rtc "I feel like this doesn't actually belong here..."
    m 1etc "Why would somebody just add the example template directly into the mod?"
    m 2tsd "They really shouldn't be allowed to contribute to this repository anymore."
    return # Ends the current dialogue
```
**For full explanations and details on all the possible keywords for Event, check the documentation for Event located in `definitions.rpy`**

For things more complicated than simple dialogue, consult the Ren'Py documentation available online.

[Original MAS contributing guide (upstream reference)](https://github.com/Monika-After-Story/MonikaModDev/wiki/Contributing-Guidelines)

## Developer tools

The inherited tools target Python 2.7. From a checkout, run `python2 tools/toolsmenu.py` (or use the path to the Python 2.7 interpreter). The menu uses its own directory; the game paths are derived from the location of the tools. Sprite puller, checker, maker and expression test generator are retained. `python2 tools/ghactions.py` is the inherited standalone sprite check, not evidence of a working CI pipeline.

### Spritepack preparation

`bash utils/mas_move_spacks /path/to/empty-output-directory` copies the released packs from this checkout to an explicitly chosen empty directory (created if missing). It produces the individual pack directories, `spritepacks.zip`, the combined `sp_combined/gifts` and `sp_combined/mod_assets` tree, and `spritepacks-combined.zip`. Requires Bash and `7z`. Use a fresh empty output directory for each run; no existing files are deleted. The source packs are not modified. This adaptation has not yet been run against the actual packs.

`bash utils/spack_renamer <prefix>` is the inherited local resource renaming helper. Run only in the intended directory of tracked PNG files; it performs `git mv`. Review the resulting changes.

### Inherited packaging (not a supported fork build)

`utils/mas_build` is retained unchanged as the original post-processing tool for ordinary and Deluxe ZIP packages. It expects an upstream-style distribution layout, including a `Monika_After_Story-…-dists` directory and sibling `spacks` directory. Its portability and package outputs have not been verified. Do not treat it as a validated build or release procedure for this fork. Reproducible packaging and CI restoration are separate tasks.
