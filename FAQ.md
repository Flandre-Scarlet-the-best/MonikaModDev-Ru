# Frequently Asked Questions (FAQ)

This is a technical reference inherited from the original Monika After Story. Installation instructions below refer to **original MAS releases**, not a released build of this fork. A reproducible fork package has not yet been confirmed.

**Table of Contents**

[Installation](#installation)

[Contributing](#contributing)

[DDLC Modding](#general-ddlc-modding)

[Inherited features and historical decisions](#features)

[Other Help](#other-help)

## Installation

### Is there a guide for installing MAS?

A guide is available in the original MAS [README.html](Monika%20After%20Story/README.html) and video guide made by Querxes available on YouTube: https://youtu.be/eH5Q4Xdlg6Y

### What do I need to play *Monika After Story*?

You will need a copy of *Doki Doki Literature Club*, which can be downloaded for free either on Steam or at http://ddlc.moe, and the zip file containing the original mod files, available on the [original release page](http://www.monikaafterstory.com/releases.html).

You do not need to download the source code from either the release page or from the repository. Those files are for development purposes only and may behave in unexpected ways if placed in your DDLC folder.

### Where do I put the files for *Monika After Story*?

**Use a fresh copy / unaltered version of DDLC. If you've had a different mod installed prior to this one, you will probably encounter issues.** (This only applies to the DDLC game, and not the `persistent` files.)

The files for *Monika After Story* must be placed directly in the `game` folder of *Doki Doki Literature Club* in order for the game to find and properly load them. To find the folder containing *DDLC*, do one of the following:

If the game was installed using Steam, right click on *Doki Doki Literature Club* and click on `Properties`. In the window that pops up navigate to the `Local Files` tab and click the button for `Browse local files...`.

If the game was installed from http://ddlc.moe or itch.io, the installation location was chosen at setup, but is likely under Program Files on a Windows computer.

If the game was installed on mac, but not through the Steam client, *Doki Doki Literature Club* can be found as a packaged app in you Applications folder. Right click on the package and select "Show Package Contents" once inside the folder, navigate to `Contents/Resources/autorun/`. This folder is the base directory for DDLC.

Once inside the base directory, place the contents of the zip archive into the `/game` directory. Ensure that the files are not in a subfolder in the `game` directory, since DDLC will not be able to locate the files that way.

### I installed the mod, but when I open *Doki Doki Literature Club* nothing has changed. What's wrong?

For some reason *Doki Doki Literature Club* is not loading the mod files. Check that the files are not inside a subfolder inside your `game` directory.

### When I try to open the game, it crashes and I see a gray screen. How do I fix this?

If the game crashes and returns a gray screen, that means that a major error has occurred and the game had to quit. The text shown is called a "Traceback" and will hopefully include an error message that will help diagnose the problem. This traceback file can also be seen by viewing `traceback.txt` in your game's DDLC base directory.

While some crashes may indicate a bug in the game, a few may indicate a problem with installation.

If the traceback includes:

```
Exception: DDLC archive files not found in /game folder. Check installation and try again.
```

Ensure that the original archive files for DDLC are still in the game folder. This will include `images.rpa`, `scripts.rpa`,`audio.rpa` and `fonts.rpa`. If these files are missing, then they will need to be replaced using a fresh installation of DDLC, downloaded from http://ddlc.moe

If the traceback includes a line like the following:

```
The label chara_monika_scare is defined twice, at
```

Then it is likely that developer files have been installed, instead of the release distribution. Ensure that the game files downloaded were from the latest release, found on the original MAS [Release Page](https://github.com/Monika-After-Story/MonikaModDev/releases), and that the file downloaded was the mod zip file and *not* the Source Code.

### What about saves?

Use a separate development installation and back up your existing `persistent` data before experimenting. MAS uses Ren'Py persistent data across sessions; replacing the DDLC game files is not the same as resetting that data. This infrastructure cleanup does not change the save directory or migration logic. See the [original MAS FAQ](https://github.com/Monika-After-Story/MonikaModDev/wiki/FAQ) for platform-specific historical guidance; the local [Windows persistence guide](docs/windows-howtopersist.pdf) is retained as an unverified historical reference.

### Where are the minigames (chess, hangman, piano...)?

Games are unlocked after spending time with Monika, whether that be viewing new
topics with her or keeping her running in the background.

## Contributing

For bugs, suggestions, dialogue or art contributions to this fork, use [its Issues](https://github.com/Flandre-Scarlet-the-best/MonikaModDev-Ru/issues) and [CONTRIBUTING.md](CONTRIBUTING.md). The [original MAS contributing guide](https://github.com/Monika-After-Story/MonikaModDev/wiki/Contributing-Guidelines) remains a reference for dialogue and art. It is not the fork's PR workflow.

## General DDLC Modding

### Is it possible to make my own DDLC mod?

Yes! DDLC has a vibrant modding community, thanks in part to Team Salvato's very clear [IP Guidelines](http://teamsalvato.com/ip-guidelines/). To get started building your own mod, you can download the [DDLC Mod Template](https://github.com/therationalpi/DDLCModTemplate) and [join in the community on reddit](https://www.reddit.com/r/DDLCMods/).

### Can I use parts of Monika After Story in my own project?

The original MAS authors published the following requests for reuse of their work. Consult [LICENSE.md](LICENSE.md) for the actual retained conditions and asset-specific restrictions:

Please follow Team Salvato's [IP Guidelines](http://teamsalvato.com/ip-guidelines/) for any project which includes original MAS work.

Please consider contacting the original MAS development team to ask permission before using the original MAS authors' work.

Please give credit to Monika After Story for the work that you use and link back to the original project at http://www.monikaafterstory.com/. Do not claim ownership of the work others have done. Where applicable, please give individual credit for things like art assets used.

The original MAS FAQ also discouraged replacement forks and recommended upstream contributions or submods. That is historical upstream guidance, not the workflow for changes to this independent fork. Retain the original authors' attribution and applicable conditions in [LICENSE.md](LICENSE.md).

## Features

The following decisions are historical context from the original MAS FAQ, not commitments or a roadmap for this fork.

- Free-text entry was removed in the original because its keyword system frequently led to dead ends and reduced the feeling of interaction.
- Original developers considered chatbot AI technically impractical at the time, citing engine and external-library limitations.
- Voice acting was not planned because of the amount of dialogue, recording time and package size; third-party voice packs were discussed as a possible future extension.
- Original developers did not plan translations themselves, but welcomed independent translation forks.
- Animation was not planned in the historical FAQ, citing engine and Live2D licensing limitations.

### How do I find the spritecode for an expression?

Because of the large increase in Monika expressions after the 0.8.0 update, a special tool was developed to help contributors preview expressions. This is known as the **Sprite Previewer**.

![Sprite Previewer](docs/spritepreviewer.png)

If the Sprite Code is in red, the expression is not defined yet even if its assets exist. Check the sprite definition and run the available sprite tools before using it in dialogue; the fork has no confirmed CI checks yet.

To add the Sprite Previewer to your MAS, copy [this file](Monika%20After%20Story/game/dev/dev_exp_previewer.rpy) to your `game/` directory.

**NOTE:** Use the previewer and sprite assets from the same source revision in a separate development installation. If Monika disappears for a sprite code, the corresponding artwork may be missing.

## Other help

For issues with this fork, use [the fork's Issues](https://github.com/Flandre-Scarlet-the-best/MonikaModDev-Ru/issues). The [original MAS Wiki](https://github.com/Monika-After-Story/MonikaModDev/wiki) is a reference for original installations, not a support channel for this fork.
