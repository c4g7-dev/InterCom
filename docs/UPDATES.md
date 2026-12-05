# Updates

> Lattice was called **InterCom** up to desktop 1.12.35-intercom.14. An install of InterCom updates
> itself to Lattice like to any other release and keeps its profile, its sign-in and its settings:
> see [From InterCom to Lattice](#from-intercom-to-lattice).

Both apps update themselves from the [releases of this repository](https://github.com/c4g7-dev/InterCom/releases).
The desktop releases are tagged `v<version>`, the Android ones `android-v<version>`; each app
takes only its own. Drafts are never offered, pre-releases only where asked for.

The builds are not code signed. A download is checked against the `SHA256SUMS` of the release
it comes from, which catches a broken download but is no proof of who made it.

## Desktop

| The update button in the rail | After an update |
| --- | --- |
| ![A download arrow with a red dot above the settings, and its card: Lattice 1.12.35-intercom.18, Ready to install, what is new in it, Click to restart and update](images/update-rail.png) | ![The What's new dialog after updating to 1.12.36-intercom.20: the release's picture across its top, What's new with the version and the day it was published, the highlights under New and Improved, a row Also in 1.12.36-intercom.19, Full release notes and Got it](images/whats-new.png) |

| Settings → Lattice | The update card over the user panel |
| --- | --- |
| ![The Lattice settings tab: the four switches, Restart to update, and what is new in the update](images/settings-updates.png) | ![The update card over the user panel at four widths: Update ready, Lattice 1.12.35-intercom.17 under it, two lines of what is new, What's new with an arrow, Later and Update across the card; Downloading update with its bar and 41 % · 78 MB / 186 MB · 12 MB/s; the ready card narrower, the release wrapped onto two lines; the mark and Update alone](images/update-card.png) |

**When it looks.** At every start, before the window opens, and 30 seconds after the start.
While it runs: every five minutes, and when you come back to the window, the computer wakes up
or the network returns (once a minute at most). Nothing pushes a release to the app; it asks,
often and cheaply:

- The frequent look asks github.com for the releases feed (`releases.atom`) with the ETag of the
  last answer. While nothing was released the answer is "304 Not Modified" without a body.
- Only when the feed changed are the releases themselves asked for, from the GitHub API: the
  last five, again with the ETag of the last answer, 8 seconds at most. This also happens every
  six hours whatever the feed says, and a minute and a half after a changed feed that showed
  nothing new (the API may answer from a copy that is a minute old).
- The API allows an address without a login 60 requests an hour, and counts unchanged ("304")
  answers too. That is why the frequent look goes to the feed, which is outside that limit: an
  hour without a release costs the API nothing.
- When GitHub refuses for too many requests (HTTP 403 or 429), nothing is asked until the time
  it names (`Retry-After`, or `x-ratelimit-reset`): a quarter of an hour where it names none,
  two hours at most. *Check now* then says how long.

With *Check for updates every few minutes* off, the releases are asked for every six hours and
nothing else is.

**At a start.** If a newer release is out, it is downloaded, checked, installed, and Lattice
comes up as the new version, with a small window saying what it is doing ("Checking for
updates…", "Downloading update · 42 %", "Installing…", "Starting…"). GitHub gets two seconds, a
start that finds nothing three at most. Offline, or when the download stalls (20 s without
progress, 5 minutes in all), Lattice starts as it is and offers the update in the app. With
`--hidden` it does the same without the window. A release that did not install at a start is
not tried at a start again; it stays behind the update button.

**While it runs.** A new release is downloaded and checked by itself. Meanwhile, and until it is
installed, the rail of spaces has an **update button** above the settings: a download arrow with
a red dot, and a ring that fills with the download. Pointing at it shows the version, where
the update stands and what is new in it. A click:

- on a ready update, installs it and starts Lattice again;
- while it downloads or is checked, is remembered: Lattice installs it and starts again by
  itself as soon as the file is verified;
- after a failure, tries again;
- for an install that cannot replace itself, opens the release page.

Nothing is installed without that click (or *Update* on the card over the user panel, *Restart
to update* in the settings or the tray menu, which do the same for a ready update). The **card
over the user panel** is the one notice of an update besides the button. Its head is the mark
and a short title that is never cut off (*Downloading update*, *Verifying checksum…*,
*Unpacking…*, *Update ready*, *Update available*, *The update failed*), with the release
("Lattice 1.12.35-intercom.17") on a line of its own, which wraps in a narrow room list. Under
the head, across the whole card: while a file comes, a bar that fills and "42 % · 78 MB / 186 MB ·
12 MB/s"; for an update that is offered, the first line of what is new (two lines at most) with
**What's new ›**, which opens the notes of every release the update brings (the release page
where there are none), then *Later* and *Update*, of one width. Where the card is too narrow for
two buttons side by side, they go one above the other, *Update* on top; a button's words are never
cut off. A click on the title of an update on its way lists the last steps with their times.
*Later* puts the card away until another release is offered or Lattice starts again; the button
in the rail stays. An error stays, with *Details* and *Retry*. Up to 1.12.35-intercom.16 the
card had the version in its title and cut it off in a narrow room list, with the buttons in the
text's column. A dot on the
settings button of the user panel says that an update is ready. Up to 1.12.35-intercom.14 a
toast at the top left said the same a second time; it is gone. The restart goes ahead also
while a file is uploading or a call is running: the upload stops and the call ends. Up to
1.12.35-intercom.15 the click did nothing then.

**What's new.** The update button's card and Settings → Lattice show the notes of the release
that is offered, and of every release between it and the one that runs, newest first. After an
update Lattice shows **What's new** once; any way of closing it counts as seen, and a first
install shows nothing. The notes are the text of the GitHub release (the section of the
[changelog](../CHANGELOG.md)), kept in the profile with the last check, so they are shown without
a connection. They are drawn as text and lists: HTML in them is not interpreted, pictures are not
loaded from anywhere, and links open in the browser.

From 1.12.36-intercom.20 on, What's new looks like a changelog. At its top is the picture of the
release that was installed, which the build takes from `docs/images` and puts into the app (a
release or a build without one shows a band with Lattice's mark), then the version and the day
it was published, and the release's **highlights** under *New*, *Improved* and *Fixed*: a short
title and one sentence each. Releases the update skipped are rows under it, *Also in … ›*, that
open to their own highlights, and **Full release notes ›** opens the newest on GitHub. The
highlights are a list at the start of the release's section of the changelog, before its
details, in this form:

```markdown
### Highlights

- New · **Roles with colours.** A member's name takes the colour of their highest role.
- Improved · **What's new, redesigned.** A picture, and the highlights under three headings.
- Fixed · **The tray at login.** Lattice no longer opens its window after an update.

### Details
```

A release without that list, every one up to .19, shows the bold lead and first sentence of each
of its changes under *What changed*.

**Settings → Lattice** has the version, *Check for updates automatically*, *Update
automatically on launch* and *Check for updates every few minutes* (both need the first), *Show
what's new after updates* (all on by default), *Check now*, and the notes of an update that is
offered. The switches, and the release whose notes you have seen, are kept in
`<profile>/intercom-updater.json`.

**Linux** (the unpacked `tar.gz`). The new archive is unpacked beside the install directory as
`<dir>.new`; on restart `<dir>` becomes `<dir>.old` (an older backup is deleted) and `<dir>.new`
becomes `<dir>`. To go back: quit, and rename `<dir>.old` to `<dir>`. The directory and the one
above it must be writable; where they are not (a package under `/opt`, an AppImage), nothing is
downloaded and the app points to the release page. Lattice then starts again with the options
it was started with.

If you start Lattice through a script of your own, let it export `INTERCOM_LAUNCHER` (its own
path), so that an update starts the script again rather than the program behind it, and
optionally its arguments, one per line, in `INTERCOM_LAUNCHER_ARGS`:

```sh
INTERCOM_LAUNCHER="$(readlink -f "$0")"
INTERCOM_LAUNCHER_ARGS="$(printf '%s\n' "$@")"
export INTERCOM_LAUNCHER INTERCOM_LAUNCHER_ARGS
exec /path/to/intercom/intercom "$@"
```

`run-intercom.sh` in this repository does this.

**Windows** (the per-user installer). The installer is downloaded to `%APPDATA%\InterCom\updates`,
checked, and run silently on restart; it starts Lattice again. A start with `--hidden` that
updates comes back with its window shown.

**Which file.** A release has this platform's file as `Lattice-<version>-linux-x64.tar.gz` or
`Lattice-Setup-<version>-x64.exe`, and for now also under the names from before the rename
(`InterCom-<version>-linux-x64.tar.gz`, `InterCom-Setup-<version>-x64.exe`): the same files, all
four in `SHA256SUMS`. Lattice takes the `Lattice-…` file where a release has it and the
`InterCom-…` one otherwise; installs up to 1.12.35-intercom.14 know only the old names.

**Never updates:** a build that is not a release, an unpackaged run, and a run with
`--no-update`.

**Logged:** every check, and every look at the feed, is an `update_check` record in the
diagnostics log with what asked for it, every step of the updater an `updater` record, every
start an `update_on_launch` record. See
[DIAGNOSTICS.md](DIAGNOSTICS.md).

### From InterCom to Lattice

1.12.35-intercom.15 is the first release under the new name. What an update from InterCom
changes is what you see: the name, the icon, the shortcuts. What it leaves alone:

- **The profile and the sign-in.** Settings and sessions stay in `~/.config/InterCom`
  (`%APPDATA%\InterCom`), and nobody is signed out. Inside, the app still goes by its old name
  where a name is an address: the profile directory, on Linux the keyring entry the stored
  session is encrypted with, the app id `chat.intercom.desktop`, the URL schemes, the
  `INTERCOM_…` environment variables, the files in the profile.
- **The program file and where it is.** On Linux the executable in the archive is still
  `intercom` (a link `lattice` sits beside it), so a launcher or key binding that starts it goes
  on working, and the install directory is replaced in place as before. On Windows the installer
  puts the new version into the same directory (`%LOCALAPPDATA%\Programs\intercom`), and the
  program file is still `InterCom.exe`; the task manager and the list of apps show "Lattice".
- **The version numbers.** They still read `1.12.3x-intercom.N`: every install compares them and
  finds the releases by their tags, and the ones from before the rename can read nothing else.

**Shortcuts on Windows.** The installer renames the Start menu shortcut and, if you kept it,
the desktop shortcut from "InterCom" to "Lattice", and the entry under *Apps* reads "Lattice".
A desktop shortcut you deleted is not made again. An icon you pinned to the taskbar keeps
working and shows the new icon, since the program file did not move; Windows knows a pin by its
shortcut file, so its tooltip says "InterCom" until you unpin it and pin Lattice again. Switches
you added to a shortcut (`--profile`, `--hidden`) are kept. The installer was built and its
script read line by line, but it could not be run where the release was made: if a shortcut is
left behind under the old name, delete it by hand and
[say so](https://github.com/c4g7-dev/InterCom/issues).

**Your own desktop entry on Linux.** The archive has no desktop entry; one you wrote keeps
working. To see the new name and icon in your launcher, change its `Name=` and point `Icon=` to
`resources/build/icon.png` in the install directory.

**The tray icon on Linux** is the mark alone in white, as panels show their other icons. On a
light panel, start Lattice with `INTERCOM_TRAY_ICON=colour` for the app's icon instead.

**The repository** is still `github.com/c4g7-dev/InterCom`, and stays so for some releases:
installs up to 1.12.35-intercom.14 take a release's files only from addresses under that name,
and GitHub's API names them under the new name once a repository is renamed, redirects or not,
so a rename now would cut every one of those installs off from updates. From
1.12.35-intercom.15 on, the app takes a release's files and pages under
`github.com/c4g7-dev/Lattice` as well (it goes on asking under the old name, which GitHub
redirects after a rename). The rename is therefore safe once the installs out there are .15 or
newer: after a few releases, not before. The same holds for the Android app. The forks with the
code were renamed right away (`lattice-element-web` and so on, see the
[README](../README.md#where-the-code-is)): nothing is downloaded from them.

### Old installs

- 1.12.35-intercom.14 and older are InterCom. They update themselves to Lattice by the files
  under the old names.
- 1.12.35-intercom.12 and older look every six hours, have no update button in the rail and
  show no release notes; they update themselves to a newer release as before.
- 1.12.35-intercom.4 and older have no updater: install a newer release by hand once.
- On Linux, 1.12.35-intercom.5 to .9 cannot install updates by themselves (their updater failed
  on the install directory): install 1.12.35-intercom.10 or newer by hand once. Windows was not
  affected.

## Android

Settings → **Lattice updates**:

- **Look for updates** (on), on any connection. While the app is on screen it asks github.com
  for the releases feed (`releases.atom`) with the ETag of the last answer: when the app is
  opened or comes back, when the network returns (once a minute at most) and every half hour.
  Only when the feed's Android releases changed are the releases themselves asked for, from the
  GitHub API, and every six hours whatever the feed says; the API allows an address without a
  login 60 requests an hour and counts unchanged answers too, the feed is outside that limit.
  In the background the releases are asked for every twelve hours. Nothing about you or your
  account is in these requests.
- **Install updates automatically** (on): a release is downloaded as soon as it is found, on
  Wi-Fi unless **Use mobile data** is on, and installed right away. It never interrupts a call:
  it waits until the call is over.
- **Offer pre-releases** (off), **Show what's new after updates** (on), **Check now**,
  **Download and install**.

| The dot on the avatar | Settings | The dialog |
| --- | --- | --- |
| ![The chat list's top bar, a red dot on the avatar](images/android-update-dot.png) | ![The settings beginning with "Update available"](images/android-update-settings.png) | ![The card "Lattice 26.11.1-intercom.14 is ready" with the first points of what is new, More, Later and Update](images/android-update-dialog.png) |

While a newer release is known, the avatar at the top of the chat list, which leads to the
settings, has a red dot, and the settings begin with **Update available**.

**What's new.** The dialog and *Lattice updates* show the notes of the release that is
offered and of every release between it and the one that runs, newest first. After an update
Lattice shows **What's new** once, when it first opens as the new version; any way of closing
it counts as seen, and a first install shows nothing. The notes are the text of the GitHub
releases, drawn as text and lists: HTML in them is not interpreted, pictures are not loaded from
anywhere, and a link is its text. From 26.11.1-intercom.20 on, What's new after an update looks
as on the desktop: the installed release's picture, built into the app, its highlights under
*New*, *Improved* and *Fixed*, skipped releases as rows that open, **Full release notes ›** and
**Got it**.

With *Install updates automatically* off, a card says "Lattice <version> is ready", with the
first points of what is new and *More* for the rest, *Update* and *Later* (24 hours for that
release). *Update* downloads on whatever connection there is, mobile data included; the card
then shows the download as a bar, and *Hide* puts it away without stopping anything: the update
is not the card's, and goes on with the card closed or the app left.

An update is one attempt at a time (26.11.1-intercom.16). Asking again while Android still waits
for its question to be answered shows the question again; an update Android is installing is
waited for; and what Android answers about an earlier attempt changes nothing. Before, each new
attempt threw away the one before it and then took that one's "aborted" for its own: "The update
was cancelled", again and again, which is what happened from the dialog on 26.11.1-intercom.15.

What happens on the phone:

1. The first update needs you once: Android asks to allow Lattice to install apps
   ("Install unknown apps"), and may ask to confirm.
2. On Android 12 or newer, later updates install without a question; on older versions Android
   asks for one tap (from a notification when Lattice is not on screen).
3. Android closes the app while it is replaced and does not let it reopen itself: a
   notification says "Lattice was updated", and a tap on it opens the app.

An APK is installed only if it has the SHA-256 the release names and is signed with the key of
the installed app; anything else is deleted and the settings say why. When Android refuses an
update, the screen shows which of its reasons it gave and the system's own message, and what
can be done about it: free storage, a phone the release does not run on, another build being
installed, or on a Samsung phone Auto Blocker, with a button to its settings. The same hint
comes up when Android asked to confirm the update and you are back in Lattice ten seconds
later with nothing installed. The installer's status code is written to the app's log. An
automatic installation that Android refused is not tried again by itself; the release is
offered in the dialog instead.

On Samsung Galaxy phones, **Auto Blocker** stops these installs too: see
[ANDROID.md](ANDROID.md#samsung-auto-blocker).

The updater came with 26.11.1-intercom.4; the feed, the dot, the notes and the hints came with
26.11.1-intercom.14. 26.11.1-intercom.5 to .7 look when the app is opened, at most every half
hour, and read a revision of one digit only: they find 26.11.1-intercom.14 as the release
`android-v26.11.1-intercom.9`, which is the same APK under a tag they can read.
Every release is signed with the same key, so a newer APK also installs over the old one by
hand.

**From InterCom to Lattice on Android.** 26.11.1-intercom.15 is the first Android release under
the new name, and installs over InterCom as any update does: the package name
(`com.c4g7.intercom.android`), the signing key, the accounts and the data are the same. A
release carries the APK twice, as `Lattice-Android-<version>-arm64-v8a.apk` and as
`InterCom-Android-<version>-arm64-v8a.apk`, both in `SHA256SUMS`, and `android-update.json`
names the second: InterCom 26.11.1-intercom.14 and older take a release only if it has the APK
under the old name, named by that file, at an address below
`https://github.com/c4g7-dev/InterCom/releases/download/`. That last rule is why this repository
keeps its name: GitHub's API gives the files of a renamed repository under its new name, and
those versions would refuse every one of them and never find a release again. From
26.11.1-intercom.15 on the app takes the APK under either name (the one `android-update.json`
states, otherwise the first that `SHA256SUMS` lists) and files below `c4g7-dev/InterCom` or
`c4g7-dev/Lattice`, so the repository can be renamed once the installs are 26.11.1-intercom.15
or newer. Both rules are tests of the updater (`ReleaseSelectorTest`), the old versions' among
them.
