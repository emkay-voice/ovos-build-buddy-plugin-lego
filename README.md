# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-build-buddy-plugin-lego/main/icon.png' card_color='#FFB300' width='50' height='50' style='vertical-align:bottom'/> Build Buddy – LEGO®

> **Concept** – an idea being tried out: built, but not yet used day to day.
> It may change a lot, or be dropped. Not in the Emkay store yet.

LEGO® building instructions for
[ovos-skill-build-buddy](https://github.com/emkay-voice/ovos-skill-build-buddy).
Made for [Emkay](https://emkay.ai), works on any OpenVoiceOS.

## How it works

- **Find a set** by number ("10266") or name ("the Apollo lander"), using the
  set list from [bricks-data](https://github.com/emkay-voice/bricks-data)
  (Rebrickable) – the same data as [Bricks](https://github.com/emkay-voice/ovos-skill-bricks).
- **The instructions** are LEGO's own free PDFs from
  lego.com/service/buildinginstructions. A big set comes in several booklets,
  and the plugin hands them over in order. There is no official API, so the
  plugin reads LEGO's page for the set.
- **The parts list** comes from the set's file in bricks-data.

LEGO's PDFs are large (up to 40 MB or more) and LEGO's site doesn't let a browser
fetch them for another page. In Emkay the plugin therefore fetches them through
[Emkay Home](https://github.com/emkay-voice/emkay-home) or another Emkay that can,
or opens the PDF in its own tab.

## Questions and ideas

Ask, share an idea or show what you made in [Emkay's discussions](https://github.com/orgs/emkay-voice/discussions) – reading needs no account. Something that doesn't work goes in this repo's [issues](https://github.com/emkay-voice/ovos-build-buddy-plugin-lego/issues).

## License

Apache-2.0. Made by [emkay-voice](https://github.com/emkay-voice), maintained by Andreas Lorensen.

LEGO® is a trademark of the LEGO Group, which does not sponsor, authorise or
endorse this plugin. Set and part data from [Rebrickable](https://rebrickable.com).
