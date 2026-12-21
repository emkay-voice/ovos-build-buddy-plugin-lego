# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-build-buddy-plugin-lego/main/icon.png' card_color='#FFB300' width='50' height='50' style='vertical-align:bottom'/> Build Buddy – LEGO®

> **Alpha** – built and being tried out, not yet used day to day. It may
> still change a lot.

LEGO® building instructions for
[Build Buddy](https://github.com/emkay-voice/ovos-skill-build-buddy) – install it
next to the skill, and "help me build set 10266" works.
Made for [Emkay](https://emkay.ai), works on any OpenVoiceOS.

## How it works

- **Find a set** by number ("set 10266") or name ("the lunar lander"), using
  the set list from [bricks-data](https://github.com/emkay-voice/bricks-data)
  (Rebrickable) – the same data as [Bricks](https://github.com/emkay-voice/ovos-skill-bricks).
  Names are LEGO's English names; when a few sets fit, the newest come first
  and Build Buddy shows them to choose from.
- **The instructions** are LEGO's own free PDFs from lego.com's building
  instructions page for the set, in the user's country. A big set comes in
  several booklets, and the plugin hands them over in order, so "next" on the
  last page of one goes on to the next.
- **From Bricks**: after "what can I build?", Bricks offers the set to Build
  Buddy, and "help me build it" starts it with this plugin.

LEGO's PDFs are large (often 20–40 MB) and LEGO's site doesn't let a web page
fetch them, so in Emkay in a browser this needs
[Emkay Home](https://github.com/emkay-voice/emkay-home) or another OpenVoiceOS.
They are fetched once and kept on the device.

## For developers

The source contract is in Build Buddy's [SPEC.md](https://github.com/emkay-voice/ovos-skill-build-buddy/blob/main/SPEC.md).
This plugin is registered as `lego` in the entry point group `ovos.build_buddy.source`,
and its product ids are bricks-data's set numbers (`10266-1`).

## Questions and ideas

Ask, share an idea or show what you made in [Store & Skills](https://github.com/orgs/emkay-voice/discussions/categories/store-skills) in Emkay's discussions – reading needs no account. Something that doesn't work goes in this repo's [issues](https://github.com/emkay-voice/ovos-build-buddy-plugin-lego/issues).

## License

Apache-2.0. Made by [emkay-voice](https://github.com/emkay-voice), maintained by Andreas Lorensen.

LEGO® is a trademark of the LEGO Group, which does not sponsor, authorise or
endorse this plugin. Set data from [Rebrickable](https://rebrickable.com).
