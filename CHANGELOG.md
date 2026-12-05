# Changelog

Versions are `<Element Web version>-intercom.<n>`: the upstream release Lattice is based on,
followed by Lattice's revision. The app was called InterCom up to 1.12.35-intercom.14, and the
numbers keep that name; the entries below say what the app was called when they were written.

## 1.12.36-intercom.20

![Top left, the member list of dev-talk: "Admin — 1" with Ada in red, "Moderator — 1" with Dee Marlow in green, then "Members — 4": Ben in a purple made lighter to read, Cy and Finn in blue, and Eli, who has no role, in the list's own colour. In the middle, the timeline of dev-talk with each sender's name in their role's colour. Top right, Dee Marlow's profile: the name in green, the chips Moderator and Regulars under it, and a Roles section with a checkbox per role, Moderator and Regulars ticked. Below, Harbour's settings → Roles: Admin, Moderator, Regulars, Night owls and Bots in rank order, each with its dot, Display separately (ticked for Admin and Moderator), its number of members, and buttons to edit and delete it, under Create role](https://raw.githubusercontent.com/c4g7-dev/InterCom/v1.12.36-intercom.20/docs/images/roles.png)

<sub>The real member list, timeline, info panel and settings with made-up people on example.org.</sub>

### Highlights

- New · **Roles with colours.** A member's name takes the colour of their highest role, in the chat, the member list and their info.
- New · **Roles as groups in the member list.** Roles shown separately list their members under a heading like "Admin — 2".
- New · **Roles in the space's settings.** Create, colour and order roles, and give them from a member's info or right-click menu.
- Improved · **What's new, redesigned.** A picture, the highlights under New, Improved and Fixed, and the full notes one click away.

### Details

- **Roles with colours**, like Discord's: a name, a colour, a rank, and whether the role is
  displayed separately in the member list. A role only gives a colour and a place in the list; it
  grants nothing, and permissions stay the power levels under Roles & Permissions. A space's roles
  apply to the space and its rooms; a room that belongs to no space can have its own. The roles
  live in the space's state, `io.lattice.roles`, and who has which in
  `io.lattice.member_roles` (one event per member, state key `_@user:server`), so the Android app
  (26.11.1-intercom.20) shows the same.
  - **A member's colour** is that of their highest role that has one, in the sender names of the
    timeline, in the member list and in their info panel. Members without a coloured role keep
    Element's colour. A colour that would be hard to read on the theme (below 3:1 against its
    background) is drawn lighter on the dark themes and darker on the light ones, in steps of 2 %
    lightness, until it is readable; what is stored is never changed.
  - **The member list** shows each role displayed separately as a group of its own, in rank
    order, under **Admin — 2**; a member is listed once, under their highest such role, and
    groups nobody is in are left out. The other members follow under **Members — 12**, the
    invited after them as before.
  - **A member's info** shows their roles as chips under their name, in rank order.
  - **Space settings → Roles** (and Room settings → Roles for a room that belongs to no space),
    for those the power levels let send `io.lattice.roles`: the roles in rank order, to drag or
    to move with the arrow keys on their handle; **Create role** with a name, a colour from 12
    swatches readable on both themes, a colour of your own (`#rrggbb`) or none, and **Display
    separately**; editing, and deleting after a confirmation (who had the role keeps the
    assignment, which is then ignored). A role's page lists its members, with a button to take
    the role away, and **Add members** searches the space's joined members.
  - **Giving roles**: for those the power levels let send `io.lattice.member_roles`, a member's
    info has a **Roles** section with a checkbox per role, and right-clicking a member in the
    member list opens a menu with the same checkboxes.
  - Without roles nothing changes: no event, no group, no chip, no tab content, and the names keep
    their colours. Which roles apply is worked out once per room and kept until one of the two
    events, the room's parents or the spaces you are in change, so a long timeline costs one
    lookup per name.
- **What's new looks like a changelog.** After an update the dialog opens with the release's
  picture across its top, **What's new** with the version and the day it was published
  (*1.12.36-intercom.20 · 5 December 2026*), and the release's highlights under **New**,
  **Improved** and **Fixed**, each heading in its own colour (the accent, a calm green, a warm
  amber) and each item a short title in bold with one sentence under it; sections with nothing in
  them are left out. The picture is the first one of the release's notes, built into the app from
  `docs/images` when the desktop app is built, so nothing is loaded from the network; a build
  without it, and an update that is only offered, show a band with Lattice's mark instead.
  Releases the update skipped are rows under it, **Also in 1.12.36-intercom.19 ›**, that open to
  their own items. At its foot, **Full release notes ›** opens the newest release on GitHub and
  **Got it** closes it, as do Escape and the close button over the picture; it scrolls within its
  frame and never grows past 80 % of the window. The notes say what to show in a
  `### Highlights` list of lines like `- New · **Roles with colours.** Names take the colour of a
  member's highest role.`; everything from `### Details` on is left to the full notes. Notes
  without highlights, every release up to .19, show the bold lead and first sentence of each
  bullet under **What changed**. The update card's line is the first highlight. The day comes
  from GitHub with the releases, so the first What's new after updating from .19 can be without
  it.

Checked: the web app's tests in the folders Lattice touches (3,037 of 3,038; the one that fails,
the Voice & Video tab of the user settings, fails the same way on 1.12.36-intercom.19), among them
198 new ones for roles: the reading of both events with every invalid case (ids, names, colours,
`hoist`, more than 50 roles, a second entry of an id, unknown fields), which roles apply (the
room's own, the canonical parent, the first parent by room ID in plain order, a parent not
joined, not a space or without `via`, none), the colours and their adjustment for each theme, the
grouping, what is written (the exact content, unknown fields and role ids kept, `{"roles": []}`
for the last role, the state key with its underscore), the store's caching and what it follows;
and 20 new ones for What's new: which picture is shown (the release the app was built for and the
file its notes name, nothing else), the day in English, American English, German and a language
the browser does not know, the rows of skipped releases, Escape, Got it and Close. The components'
tests (143 files), among them 31 new ones for the Roles tab, the checkboxes, the menu, the chips
and a name in a role's colour on each theme, and 23 new ones for reading highlights (each
category, lines not in the form, a wrapped line, `### Details` and everything after it never
shown, the fallback cut to its first sentence). The desktop's (614), among them the build's step
that picks the picture, on made-up changelogs and on the real ones of .19, .18 and .13. The
typechecks of the web app, the components and the desktop, oxlint, oxfmt and the strings through
pnpm i18n. The picture above is the real member list, timeline, profile and settings, and
What's new in the docs is the real dialog, drawn in Chromium against a made-up homeserver. Not checked: nothing was sent to a real server
(the writes were checked against a stand-in client), dragging was checked with synthetic events,
not a mouse, and the app was not started, so What's new was not seen after a real update.

## Android 26.11.1-intercom.20

| Names in their roles' colours | Hoisted roles in the member list | A member's roles on their profile |
| --- | --- | --- |
| ![A conversation under Today: Ada's name in red (Admin), Bruno's in green (Moderator, above his Regulars), Dmitri's in blue (Regulars), Elif's in a navy made lighter to read on the dark theme (Night owls), and Fiona's, who has no role, in Element's orange for the user ID](https://raw.githubusercontent.com/c4g7-dev/InterCom/android-v26.11.1-intercom.20/docs/images/android-roles-timeline.png) | ![The People screen: 1 Invited, Hana in blue; Admin — 1, Ada in red; Moderator — 2, Bruno and Chiara in green; then 3 People, Dmitri in blue first](https://raw.githubusercontent.com/c4g7-dev/InterCom/android-v26.11.1-intercom.20/docs/images/android-roles-member-list.png) | ![Bruno's profile: the name in green, under his user id the chips Moderator (green dot), Regulars (blue), Night owls (navy made lighter) and Event team (grey dot, no colour), then Verified](https://raw.githubusercontent.com/c4g7-dev/InterCom/android-v26.11.1-intercom.20/docs/images/android-roles-profile.png) |

<sub>Drawn from the app's own previews, with made-up people of example.org in a made-up space with five roles.</sub>

### Highlights

- New · **Roles with colours.** Names take the colour of a member's highest role, as on the desktop.
- New · **Roles in the member list.** Roles shown separately get a group of their own, like "Admin — 2".
- New · **Roles on profiles.** A member's roles appear as chips under their name.
- Improved · **What's new, redesigned.** A picture, the highlights under New, Improved and Fixed, and the full notes one tap away.

### Details

`android-v26.11.1-intercom.20`, based on Element X Android 26.11.1. Call library 0.1.2-intercom.10, RTC core
0.5.0-intercom.5, as in 26.11.1-intercom.19.

- **Roles with colours**, as on the desktop, shown only: roles are made and given on the desktop. A space's
  `io.lattice.roles` lists its roles in rank order, each with a name, an optional colour and *Display separately*
  (hoist), and `io.lattice.member_roles` gives each member theirs. They are read exactly as the desktop reads them:
  only the first 50 entries, an entry with a bad id, name, colour or hoist dropped, the first of two with one id
  kept, unknown role ids in a member's list ignored. The roles of a room are the room's own, else those of its
  canonical parent space, else those of the first joined parent space by room ID that has roles. A parent space
  counts only when you have joined it and the link (the room's `m.space.parent` or the space's `m.space.child`)
  names at least one server in its `via`.
- **A member's name in the colour of their highest coloured role** in the timeline, the member list and their
  profile. A colour that does not reach 3:1 against the theme's background is made lighter (dark theme) or darker
  (light theme) in small steps of lightness until it does; the colour in the event is never changed. A member
  without a coloured role keeps Element's colour (from the user ID in the timeline, the text's colour in the list).
- **Hoisted roles are groups of their own in the member list**, in rank order, each headed *Admin — 2*. A member
  appears once, under their highest hoisted role; everyone else stays under *Invited* and *People* as before, a
  search narrows the groups too, and a group nobody is in is not shown.
- **A member's roles as chips on their profile**, in rank order, each with a dot in the role's colour (grey for a
  role without one), under the user ID.
- **How the app gets them.** The sync of Element X cannot be asked for other state events than its own, so the
  roles are read from your homeserver with the session's token: the room's `io.lattice.roles`, then, for a room
  without its own, the same for its parent spaces in the order above, and then the state of the room that has the
  roles, once for all the rooms of that space. They are read when a room, its member list or a member's profile is
  opened, every two minutes while it is open, and at once when the sync brings a change of them to the phone; they
  are kept in memory, per space, for the rest of the session. The room list reads nothing and the timeline does not
  wait for them. In a room whose spaces have no roles nothing changes.
- **What's new looks like a changelog**, as on the desktop. After an update the dialog opens with the
  release's picture across its top, built into the app from `docs/images` when the app is built (nothing is
  loaded), **What's new** with the version and the day it was published, and the release's highlights under
  **New**, **Improved** and **Fixed**, each heading in its colour and each item a short title with one sentence
  under it. Releases the update skipped are rows, **Also in 26.11.1-intercom.19 ›**, that open to their own
  highlights; **Full release notes ›** opens the release on GitHub, and **Got it**, the close button, Back or a
  tap outside close it. It scrolls inside a card of at most 480 dp, and TalkBack reads its headings as headings
  and the picture by its description. Notes without highlights, every release up to .19, show the lead and first
  sentence of each change under **What changed**. The update offer shows the first three highlights of the
  release it offers and **What's new ›**, which opens the same dialog over it, with Lattice's mark instead of a
  picture, as that release is not installed yet; closing it goes back to the offer.
- **Not tested on a phone.** The timeline, the member list and a profile were drawn in the test environment's
  renderer (Paparazzi) from the app's own previews, in the dark and light themes, and the pictures were looked at.
  The reading of the events is tested against the spec's example and every invalid case it names, the choice of
  the space against made-up parents (the room's own roles, the canonical parent before a parent earlier by room ID,
  a canonical parent not joined skipped, a link without a via), the colours against the 3:1 rule on both themes for
  a grid of colours, the groups and chips through the screens' presenters, the reading from the homeserver against
  a stand-in server (a refused token renewed once, a room without the event, an answer that is not JSON), what was
  known kept when a request fails, and the timing against a test clock: 65 new tests. Nothing was tried against a
  real server or with roles made on the desktop. The chat screen's unit tests (714) pass as before.
  What's new is tested in the update feature's 147 tests: the reading of highlights against the desktop's
  cases (16; wrapped lines, the fallback and its cut at 200 characters, `### Details` never shown), the day (4),
  which picture is shown (3), the dialog's content (3), which releases are shown (15) and the presenter (13, 4 of
  them new); the build's step against a made-up changelog (the picture of the right section, not one in a code
  block, and nothing, with the build going on, without a changelog); and the dialog was drawn in Paparazzi in four
  states, dark and light, and looked at. It was not seen in a real window on a phone or after a real update.
  Code checks: ktlint, detekt, Konsist (50); the debug app compiles.
- Known limitations: roles cannot be made or given on Android in this release. The first time a room is opened
  after the app starts, names show in Element's colours until the roles have been read. The colour does not reach
  the room list, mentions or the voice channels' rows. The requests go out with Android's own HTTP client,
  as the room creation of earlier releases does, so they do not follow the app's proxy setting.

## 1.12.36-intercom.19

![Left, the call's share dialog: Text / sharp chosen, resolution 1440p, under Advanced a custom bitrate of 12 Mbps, and at its foot "Text / sharp · 1440p · 30 fps · No audio" with "Limited by the server to 5 Mbps" under it. Right, the connection card over the user panel: Good, ping 30 ms with its graph, packet loss, jitter, server sfu.example.org, UDP, end-to-end encryption, the microphone, the screen share at 2560×1440 · 30 fps · 4.9 Mbps, then "Screen share limited by the server to 5.0 Mbps" and "Camera limited by the server to 5.0 Mbps"; under it Voice connected in Lounge with the camera on and Stop sharing, and Ada, online](https://raw.githubusercontent.com/c4g7-dev/InterCom/v1.12.36-intercom.19/docs/images/server-budget.png)

<sub>The real dialog and card with made-up figures: a call of five on a server with 20 Mbit/s for calls.</sub>

- **Based on Element Web 1.12.36 and Element Call 0.29.0.** Among upstream's changes: document
  previews are out of Labs, the logout dialog checks a recovery key without leaving it, a call
  can be joined again after a reload, and the new timeline (Labs) has keyboard navigation and its
  own way to jump to an event. Lattice handed RoomView's shortcuts to the new timeline its own
  way; it now uses upstream's, and Escape, Shift+PageUp, PageUp and PageDown, Ctrl+Home and
  Ctrl+End do what they did in .18. Element Call 0.29.0 opens the camera in the lobby at the
  resolution the call sends, 1080p in Lattice, so it is not opened a second time on joining;
  when a picked microphone or camera is gone, only that one falls back to another device, and a
  device switch in the call that fails goes back to the device the track had.
- **The server's budget for calls.** Lattice Server publishes in its `.well-known/matrix/client`
  how much it can send to calls, 80 % of its uplink:
  `"io.lattice.media": { "server_egress_budget_mbps": 20 }`. Lattice reads it and holds the
  screen share and the camera's full layer each to the budget divided by the people watching
  (everybody in the call but you): with 20 Mbit/s and five in the call, four watch, so 5 Mbit/s.
  It never goes below 1.5 Mbit/s for 1080p (0.67 for 720p, 2.67 for 1440p), and never above what
  you chose: it only ever lowers, a custom bitrate included. It follows people as they come and
  go; the frame rate is left as it is. The share dialog says **Limited by the server to 5 Mbps**
  under its summary when the budget would hold the share back with the people in the call now,
  and the connection card says **Screen share limited by the server to 5.0 Mbps** and **Camera
  limited by the server to 5.0 Mbps** under its figures while it does. A server that publishes
  no budget, or something that is not a number from 0.001 to 100 000 (a string, zero, a negative
  or absurd number), changes nothing: the call keeps the budget of its own configuration, 300
  Mbit/s for the server's uplink of which 80 % is shared between the viewers of an automatic
  share, as in .18.

- **Lattice Server**, your own server for Lattice on one Linux machine
  ([server/README.md](https://github.com/c4g7-dev/InterCom/blob/v1.12.36-intercom.19/server/README.md)):
  `server/lattice-server install` asks for the domain, the admin, how people sign up (invite
  codes, open or closed), federation and the extras, makes every secret on the machine, prints
  the DNS records and ports, and brings up Synapse, Matrix Authentication Service, LiveKit with
  its token service, Traefik with TLS and HTTP/3, and as chosen ntfy for push, Element Web, an
  admin interface, a moderation bot and TURN. It publishes the call budget above and the call
  transport the Android app's native calls need. Only the official upstream images are used,
  pinned in `versions.env`: `check-updates` says what is new, `update` takes a dump of the
  databases, moves the pins, restarts and runs the doctor, `rollback` goes back;
  `timer enable` checks weekly, and with `--auto-patch` installs fix releases on its own and rolls
  back by itself when the doctor finds something that worked before broken. `server/doctor
  example.org` checks any server from outside the way Lattice needs it (well-known, client and
  federation APIs, sign-in, the call transport and its token, TURN, push), and `--deep` with an
  access token gets a call token and opens the SFU's WebSocket. Accounts and invite codes go
  through the authentication service's admin API, so no password is ever on a command line. For
  [matrix-docker-ansible-deploy](https://github.com/spantaleev/matrix-docker-ansible-deploy),
  `server/lattice-playbook` writes Lattice's settings into its inventory instead (the playbook is
  a submodule pointing at upstream). Tried on this machine with every option on, on a made-up
  domain: the doctor 25 of 25 (30 of 30 with `--deep`), sign-up with an invite code, backup,
  update, rollback, restore, and an automatic update rolled back on purpose; not tried: Let's
  Encrypt, the weekly timer, a call with real media, federation and the playbook route.

Checked: the call's unit tests (1,676; 1,614 before the merge), among them the budget's arithmetic
and its URL parameter with bad values (words, signs, exponents, zero, absurd numbers), the camera
held to the budget in a call of three and never raised, and the share dialog's line; the web app's
tests in the folders Lattice touches (2,535; 2,481 before), among them the reading of the
well-known (a string, zero, a negative or absurdly high number, no key) and the widget's URL; the
components' (1,285), among them the connection card's two lines, and the desktop's (602); the
typechecks, oxlint, the call's knip and translations, and the components' strings through pnpm
i18n; the embedded call and the web app built for production, with the budget's parameter and the
new lines in them (the desktop app was not packaged); the dialog and the card drawn in Chromium
for the picture. Not checked: no call was made (no LiveKit here), so the budget was not seen
holding back a real share or camera, and what the SFU sends was not measured; the app was not
started. A call made through Element's React component (Labs, *Render Element Call as a React
component instead of a widget*) uses Element's published component 0.28.2 and does not get the
budget. The Android app reads it too, in its native call (26.11.1-intercom.19).

## Android 26.11.1-intercom.19

| The server's budget on the connection's card | Who is in a space's voice channels |
| --- | --- |
| ![The call's connection card: Good with three green bars, ping 30 ms with a graph of the last minute, packet loss, jitter, server, encryption, the video codec, the camera at 1280×720 · 30 fps · 2.4 Mbps and the screen share at 1920×1080 · 30 fps · 2.4 Mbps, then "Screen share limited by the server to 2.5 Mbps" and "Camera limited by the server to 2.5 Mbps"](https://raw.githubusercontent.com/c4g7-dev/InterCom/android-v26.11.1-intercom.19/docs/images/android-server-budget.png) | ![A space's screen under Voice channels: Lounge, with a green speaker, and under its name Ada speaking in a green ring, Bob sharing his screen (LIVE) and muted, Charlie muted and deafened; then Music, not joined, with Join](https://raw.githubusercontent.com/c4g7-dev/InterCom/android-v26.11.1-intercom.19/docs/images/android-space-voice-channels.png) |

<sub>Drawn from the app's own previews, with made-up people and figures: a call of nine on a server with 20 Mbit/s for calls.</sub>

`android-v26.11.1-intercom.19`, based on Element X Android 26.11.1. Call library 0.1.2-intercom.10, RTC core
0.5.0-intercom.5, as in 26.11.1-intercom.18.

- **The server's budget for calls**, as on the desktop. Lattice Server publishes in its
  `.well-known/matrix/client` how much it can send to calls:
  `"io.lattice.media": { "server_egress_budget_mbps": 20 }`. The native call reads it once per
  call, with the session's client, from the host of your server name, and holds the screen share
  and the camera's full layer each to the budget divided by the people watching (everybody in
  the call but you): with 20 Mbit/s and nine in the call, eight watch, so 2.5 Mbit/s. It never
  goes below 1.5 Mbit/s for 1080p (0.67 for 720p, 2.67 for 1440p), and never above what would be
  sent without it: it only ever lowers. The frame rate is left as it is. The connection card says
  **Screen share limited by the server to 2.5 Mbps** and **Camera limited by the server to 2.5
  Mbps** under its figures while it does. A server that publishes no budget, or something that
  is not a JSON number from 0.001 to 100 000 (a string, zero, a negative or absurd number), or a
  well-known that cannot be fetched, changes nothing.
- **A space's screen lists who is in each voice channel** (Labs → *Voice channels*), under the
  channel's name, as the room list does and from the same source, so with the same names and, in
  a native call, the same green ring, crossed microphone, **LIVE** and crossed headphones. The
  speaker of the channel you are in is green.
- **Not tested on a phone.** The card and the space's screen were drawn in the test environment's
  renderer (Paparazzi) from the call library's and the app's own previews, in the dark and light
  themes, and the pictures were looked at. The budget is tested as arithmetic (the division by
  the people watching, the floor at four picture sizes, a grid of bitrates, sizes, people and
  budgets where it never raises anything, LiveKit's own bitrate for the camera), through the
  call's controller against a fake RTC session (the budget following people as they join and
  leave, a failing, slow or invalid budget changing nothing, the camera waiting for it, the
  card's lines) and the well-known against made-up JSON (bad values, a missing key, not JSON,
  ports and IPv6 in the server name) and a stand-in client. Who is in a space's voice channels is
  tested against a stand-in for the room list's source and made-up room states. A call against a
  real server publishing a budget, with people coming and going, was not tried, and what LiveKit
  really sends under the cap was not measured. Code checks: ktlint, detekt, Konsist; the debug
  app compiles.
- Known limitations: the RTC core sets a track's encoding only when it publishes it and has no way
  to change it afterwards, so the budget counts the people in the call **when the share starts,
  or when the camera is first turned on** in the call; the desktop follows them as they come and
  go. A share started again takes the new count. Following them in a running share needs a change
  of the core (setting the sender's encoding on a published track), planned for a later core. The
  WebView call (Labs → *Native calls* off) does not read the budget, and the share sheet has no
  *Limited by the server* line as the desktop's share dialog has. The space's screen knows who is
  in a voice channel only once you have joined it; a voice channel you have not joined still
  opens its preview there.

## 1.12.35-intercom.18

![Settings → Voice & Video: Input mode with Voice activity chosen, Input sensitivity with "Automatically determine input sensitivity" on and a level meter, green, with the line where the microphone opens, and Noise suppression Off, Standard and Strong](https://raw.githubusercontent.com/c4g7-dev/InterCom/v1.12.35-intercom.18/docs/images/voice-settings.png)

<sub>The real settings with a made-up account.</sub>

- **Voice activity or push to talk.** Settings → Voice & Video and the call's audio settings
  have the same voice settings, kept in one place: a change in one shows in the other and
  applies to a call that is on.
  - **Voice activity** (the default) sends the microphone only while you speak. It opens on the
    first loud 2.5 ms of a word without holding anything back, and stays open 220 ms after it,
    so that neither the start nor the end of a word is cut. **Automatically determine input
    sensitivity**, on by default, puts the threshold 14 dB above the room's noise and follows
    it; turned off, a slider under the meter sets it. The meter shows the microphone's level, the
    threshold and, in green, when the voice goes through. While the microphone is closed the
    call sends digital silence, so nobody hears the room and the ring of who speaks follows the
    voice.
  - **Push to talk** sends the microphone while you hold a key or a mouse button (the middle or
    a side button), recorded in the settings. A **release delay**, 200 ms at first and up to a
    second, keeps the end of the last word; two short sounds of Lattice's own, a rising and a
    falling glide, on the call's speakers, say when the microphone opens and closes (they can be
    turned off). It never unmutes: muted or deafened, the key sends nothing and plays nothing.
  - The key works while Lattice has the focus, in the call and around it; a key that types is
    left to a text field that has the focus, and the key is let go when the window loses it. For
    a key that works in every window, the compositor runs `intercom --ptt-down` when it goes down
    and `intercom --ptt-up` when it comes up; in Hyprland:

    ```ini
    bind  = , mouse:276, exec, intercom --ptt-down
    bindr = , mouse:276, exec, intercom --ptt-up
    ```

    Each command says when it was started, so that on a quick tap a release that arrives
    before its press is not undone by it. Electron's global shortcuts cannot tell a key being let
    go, so there is none for push to talk: on Windows it works while Lattice has the focus.
- **Noise suppression Off, Standard or Strong.** *Standard* is the browser's own, as before.
  *Strong* is RNNoise 0.2, which takes out keyboards, fans and voices in the background. It runs
  in a worker of its own beside the voice activity gate, and only *Strong* adds delay: RNNoise's
  own 20 ms. Without it each 10 ms of sound is sent as it comes, 0.2 ms later (measured; the
  usual way, through an AudioWorklet, would have added 20 ms to every voice). It takes about a
  tenth of one core. *Strong* needs the microphone at 48 kHz, which the browser delivers whenever
  echo cancellation is on; otherwise the browser's suppression runs and the settings say why.
  Element's noise suppression switch, which never reached the call, is gone into these settings;
  voice messages follow the choice. In a browser that cannot process the microphone (Firefox,
  Safari) the call sends it as it is, and its settings say so.
- **Toasts go under a dialog or menu of the call**, the known issue of 1.12.35-intercom.17. While
  the call's share dialog, its settings or one of its menus has the window, a toast is under it,
  as under the app's own dialogs, and over the call again once it closes.
- Started in the tray at login, Lattice stays there when it installs an update on launch; up to
  .17 it came back with its window open.

Checked: the call's unit tests (1,614) and browser tests (13), among them the voice pipeline on
real tracks in Chromium: the microphone passed through untouched with the gate open and as
silence on every channel while it is closed, 0.2 ms added (at most 0.6 ms) measured by clicks on
both tracks, RNNoise loaded and running at 48 kHz on about 10 % of a core and refused at
44.1 kHz, push to talk silent and then sending, stopped cleanly while still starting; the built
embedded call's worker and RNNoise in Chromium (a beep at −54 dB came out at −80 dB with
*Strong*, unchanged without it); the web app's tests in the folders it touches (1,640; the notification settings' test had
lacked a stand-in for moving the read marker since .17, and has it now) and the desktop's (577); the typechecks, oxlint, knip and the call's translations; the toasts
drawn with the built theme in Chromium, over a call, under its dialog while it has the window
(and over it with the order of .17), over it again once it closes; both voice settings rendered
in every state, the slider's thumb on the meter's line within 1.5 pixels. Not checked: the app
and the Windows installer were not started, so RNNoise and the worker were not loaded from the
app's own `vector://` and `--ptt-down`/`--ptt-up` did not reach a running Lattice; no call was
made (no LiveKit here), so the processed microphone, the ring of who speaks and push to talk were
not tried in a call; nothing was listened to: RNNoise's sound, robotic artefacts, the words' ends
and the push to talk sounds are to be heard; how fast a press from the command line arrives (it
starts a second process) was not measured; `bindr` on a mouse button was not tried in Hyprland;
Firefox and Safari were not tried.

## Android 26.11.1-intercom.18

| Calls in the timeline | The connection's card | A focused tile | Voice channels (Labs) |
| --- | --- | --- | --- |
| ![Call tiles in a chat: a running call with its people, its clock and Join; Call ended · 6 s; Missed call with Call back](https://raw.githubusercontent.com/c4g7-dev/InterCom/android-v26.11.1-intercom.18/docs/images/android-call-tiles.png) | ![The call's connection card: Good with three green bars, ping 30 ms with a graph of the last minute, packet loss, jitter, server, encryption, the camera's and the screen's size, frame rate and bitrate](https://raw.githubusercontent.com/c4g7-dev/InterCom/android-v26.11.1-intercom.18/docs/images/android-connection-card.png) | ![A call of six: Bob's tile large under the top bar with a grid button and a fullscreen button in its corner, the others in a strip of three under it](https://raw.githubusercontent.com/c4g7-dev/InterCom/android-v26.11.1-intercom.18/docs/images/android-tile-focus.png) | ![Voice channels in a space: Text channels general and announcements; Voice channels Games with Dana, Lounge green and Connected with Alice speaking, Bob sharing his screen (LIVE) and muted, Charlie muted and deafened, and Music, empty](https://raw.githubusercontent.com/c4g7-dev/InterCom/android-v26.11.1-intercom.18/docs/images/android-voice-channels.png) |

<sub>Drawn from the app's own previews, with made-up people and text.</sub>

`android-v26.11.1-intercom.18`, based on Element X Android 26.11.1. Call library 0.1.2-intercom.9, RTC core
0.5.0-intercom.5, as in 26.11.1-intercom.17.

- **A call is one tile in the timeline**, as on the desktop: who started it, the people in it
  and its running time with **Join** while it runs (*In call* when you are in it); afterwards
  *Call ended* with how long it took ("6 s", "4 min", "1 h 12 min"), *Missed call* with **Call
  back** or *No answer* for a ring nobody took, or *Call declined*. A ring that is still
  ringing says *Ada is calling* / *Calling…*. Two announcements of the same call (same room and
  caller, within 30 seconds) make one tile. The tile learns what became of the call from the
  call membership events of the loaded history, which have no rows of their own; a day that
  had nothing but them loses its date separator.
- **Uploads say how far they are, and a failed one can be sent again on its own.** In the
  tray above the message field each card shows its percentage (*42%*) with a bar, and a failed card
  has its own retry button (on the picture, or in the file's icon), which sends that one and
  leaves the draft as it is. In the timeline a picture or video of yours that is on its way
  shows its progress over it and a **Retry** pill when it failed; a file shows a ring, or a red
  retry in its icon's place. A retry after a network failure sends again at once; other
  failures open the dialog that explains them.
- **Signal bars in a call**, beside the call's name: three green, two amber or one red, from
  the ping and the packet loss with the desktop's limits (good under 120 ms and 2 %, fair
  under 250 ms and 6 %), one red while your media reconnects. A tap opens **the connection's
  card**: the ping with a graph of the last minute (a finger on it reads a second off) and the
  average, packet loss and jitter of what you receive, the server, the encryption, the video
  codec, and the size, frame rate and bitrate of your camera and your screen, with a note when
  the network or the phone holds them back. The ping is a TCP handshake with the call's server
  (the SFU the room's transport names, else its token service): every five seconds while the
  call is on screen, every second while the card is open, never while it is minimised.
- **Focus a tile**: from three tiles on, a tap on a tile shows it large with the others in a
  strip, under it (three to a row) or, held sideways, in a column beside it. A tap on a tile of
  the strip focuses that one; a tap on the focused tile hides the controls as before. In its
  corner, with the controls, **fullscreen** and **back to everyone**; Back does the same, after
  leaving fullscreen first. A double tap still goes straight to fullscreen. A shared screen
  is an ordinary tile of the strip while another tile is focused.
- **Back in a call** leaves fullscreen, then a focused tile, and only then minimises the call.
- **Deafen in the minimised call's bar**, beside the microphone, as the desktop's user panel
  has them side by side while in a call. The bar is a phone's *Voice connected* strip: the
  microphone, deafen, the room (a tap goes back to the call) and leave.
- **Voice channels**, as on the desktop, in Labs (*Settings → Labs → Voice channels*, off by
  default). A call room (`org.matrix.msc3417.call`, and Element's video rooms) is a voice
  channel: a speaker where a room has its avatar, green while you are in its call, and under it
  the people in the call, each with their avatar and name, as they join and leave. While you
  are in the call too: a green ring for who speaks, a crossed microphone for who is muted,
  **LIVE** for a screen share, and crossed headphones by your own name when you are deafened.
  **One tap joins** its call without opening the room; with the native call it leaves the call
  you were in first, and tapped while you are in it, it shows the call. A long press opens the
  menu, which starts with **Open chat**. With a space chosen in the room list, its rooms are
  split into **Text channels** and **Voice channels**, under their titles, a room without an
  avatar having the desktop's `#`; the space's own screen does the same (its spaces first), and
  a tap on a voice channel you have joined there joins its call too. A space's menu has **New
  text channel** and **New voice channel** in place of *Create room*: the room is made the way
  the desktop makes it (a call room for a voice channel, the call's member events open to all,
  and every member of the space can join it), added to the space and opened, with no
  invitation step. **A voice channel rings nobody**: joining one with the native call sends no
  call notification, and a call announced in one by another client shows neither a ringing
  screen nor a notification, as on the desktop.
- **Not tested on a phone.** Everything above was drawn in the test environment's renderer
  (Paparazzi) from the app's and the call library's own previews, in the dark and light themes
  where the view has both, and the pictures were looked at; a call's screen was drawn upright
  and sideways. The call tiles are tested against made-up event JSON (rings, notifications,
  joins and leaves, a call announced twice, a missed one); a real call between two phones was
  not tried. The upload progress and retry are tested against a stand-in for the upload; an
  upload to a real server, a network that drops mid-upload and the retry after it were not
  tried. The connection's numbers are tested against made-up counters and pings; the ping
  against a real call server, and how the bars behave on mobile data or a poor Wi-Fi, were not
  tried. The focus is tested as layout arithmetic, through the screen's state (tap, double
  tap, the tile leaving, Back) and with its buttons on screen; how it feels with live video was
  not tried. Deafen in the bar is tested on the bar and through the minimised call
  to the call's controller. The voice channels were drawn in the room list (none in use,
  people in two, you in one) and on a space's screen; the room type, the creation request with
  its power levels, the quiet join, the push filter and who is in which channel are tested
  against stand-ins (a made-up creation event in the local store, a recorded request, a fake
  call controller and room list). A voice channel created on a phone and seen on the desktop,
  a join from the list with others in the call, and the list following people as they come
  and go on a real server were not tried. Code checks: ktlint, detekt, Konsist; the debug app
  compiles.
- Known limitations: the core reports only what you receive, so the card has no packet loss
  for what you send, no transport (UDP, TCP, TURN), and no microphone codec or bitrate, which
  the desktop's card has. The server is the one the room's transport names: where that is the
  token service and the SFU is elsewhere, the ping is to the token service. A call's tile
  knows only the loaded history: for an old call whose start is further back it says *Call
  ended* without its length. The desktop's *Decline* on a ringing tile is not there; the
  phone's ringing screen has it. Voice channels: who speaks, who is muted and who shares come
  from the native call (*Native calls* in Labs, on by default); with the WebView call only who
  is there shows, and a call started in a voice channel from the WebView may still notify the
  room. The space's screen does not list who is in each voice channel, and a voice channel you
  have not joined opens its preview there rather than its call. The names under a voice
  channel are the people's names in that room, read when they first appear.

## 1.12.35-intercom.17

![The update card at four widths: "Update ready" with the release on a line of its own, two lines of what is new, What's new › and the buttons Later and Update across the card; the card while downloading, with its bar and "41 % · 78 MB / 186 MB · 12 MB/s"; the same card narrower, the release wrapping; the mark with Update alone](https://raw.githubusercontent.com/c4g7-dev/InterCom/v1.12.35-intercom.17/docs/images/update-card.png)

<sub>The real card with made-up text, at 300, 300, 220 and 80 pixels.</sub>

- **The update card reads well at every width.** In a narrow room list its title, "Lattice
  1.12.35-intercom.16 is ready", was cut off after "Lattice 1.12.35-int…", the line of what is new
  after a few words, and *Later* and *Update* sat in the column of the text, beside the mark, with
  *Later* in the middle of the card. Now the head is the mark and a short title that is never cut
  off (*Update ready*, *Downloading update*, *The update failed* and so on), with the release on a
  line of its own that wraps where it must. Under it, across the whole card: the first line of
  what is new, on two lines at most, and **What's new ›**, which opens the notes of every release
  the update brings (clicking the line did that before, but nothing said so); then *Later* and
  *Update* of one width. Where the card is too narrow for both side by side, they go one above
  the other, *Update* on top; a button is never narrower than its words. A download shows its bar
  and "41 % · 78 MB / 186 MB · 12 MB/s" across the card, an error *Details* and *Retry* the same
  way.

Checked: the card's tests (27) and its view model's (13), at widths from 80 to 400 pixels in
every state, and its pictures; the typecheck of the web app and of the components; the
attachment tray's Playwright specs against a test homeserver (12, in both composers: Enter
with files and no text, the text as the gallery's caption, Escape, Backspace, pasted pictures,
a file over the server's limit, an encrypted room); a toast drawn over a running call, against a test
LiveKit server; `SHA256SUMS` of all four files; the version, the new code and the absence of
build paths in both archives. Not checked: the app and the Windows installer were not started.
Of upstream's Playwright specs next to the tray's, 11 fail with Lattice: six comparisons with
screenshots of Element's look, and five of the file panel, where a dialog stays over the room's
header; they were not looked into. Known: a toast is drawn over a dialog of the call too (the
share dialog, the call's settings), where the dialog should be on top; to be fixed.

## Android 26.11.1-intercom.17

| Attachments above the message field | Unread messages above | Far back |
| --- | --- | --- |
| ![Two pictures and a PDF as cards above the message field, the second picture with a spinner while it is sent, the others with a ✕; "Photos from Saturday" typed in the field](https://raw.githubusercontent.com/c4g7-dev/InterCom/android-v26.11.1-intercom.17/docs/images/android-attachment-tray.png) | ![A dark bar along the top of a chat: "12 new messages since 12:34" and Mark as read in the accent](https://raw.githubusercontent.com/c4g7-dev/InterCom/android-v26.11.1-intercom.17/docs/images/android-unread-bar.png) | ![A dark bar above the message field: "You're viewing older messages" and a Jump to present button; below it the same with "New messages below"](https://raw.githubusercontent.com/c4g7-dev/InterCom/android-v26.11.1-intercom.17/docs/images/android-jump-to-present.png) |

<sub>Drawn from the app's own previews, with made-up text.</sub>

`android-v26.11.1-intercom.17`, based on Element X Android 26.11.1. Call library 0.1.2-intercom.8, RTC core
0.5.0-intercom.5, as in 26.11.1-intercom.16.

- **The buttons of the message field are on the line of the text, now measured where they are
  placed.** 26.11.1-intercom.15 and 26.11.1-intercom.16 lifted the attachment button, the send or
  microphone button and the emoji by a distance worked out from the field's height with one line,
  measured on an earlier frame or estimated from the font size. Rendered at font sizes of 100, 115
  and 130 %, with the field as tall as its text and taller (as a phone's own font makes it),
  26.11.1-intercom.15 had them up to 9 dp below the middle of a taller field, 26.11.1-intercom.16
  up to 3 dp off with one line and 6 to 9 dp above the last of three lines. The text input now says where the centre of its last line is, read
  from the text as it was just measured, and the buttons are placed on it in the same layout
  pass: within 1 dp of the middle with one line and of the last line with more, in the plain and
  in the formatting editor. A long line that wraps grows the field to its lines and no more.
- **Pictures and files wait above the message field**, as on the desktop and in Discord. What
  is picked with **+** (gallery, camera, files) becomes a card above the field, a thumbnail for
  a picture and the name and size for any other file, each with a ✕, and you go on typing or
  pick more. *Send* sends all of it: the files each as a message, then the pictures as one
  gallery with the text as its caption; without pictures the text follows the files as a
  message of its own. A reply goes with the first message. While a card is sent it shows a
  spinner; one that fails stays, marked, and is tried again with the next *Send*; a file over
  the server's limit is marked *Too large* at once (a picture or video once it is made smaller)
  and is not sent. The room's encryption applies as to any upload. While a message is edited,
  and with Labs → *Attachment tray* turned off, an item opens the preview screen as before.
  Sharing into Lattice from another app is unchanged.
- **Unread messages above are a bar along the top**: *12 new messages since 14:32*, which shows
  the first of them, and **Mark as read**, as on the desktop. It replaces the round button with
  the chevron, and stays below the pinned messages.
- **Far back, a bar above the message field**: *You're viewing older messages* (or *New messages
  below* when some came in) and **Jump to present**, from one and a half screens away from the
  newest message or when the newest are not loaded. Closer to the bottom the round button stays.
- **Not tested on a phone.** The message field was laid out in the test environment's renderer,
  at three font sizes, empty, with one line and three, in both editors, also with a field made
  taller than its text; its tests compare the buttons with the field and with the last line to
  1 dp at seven font sizes. Phone fonts were not tried. The tray is tested against a stand-in
  for the upload (one batch for pictures with the caption, the files and then the text, a file
  too large, a failure and the retry); an upload to a real server was not tried, nor the camera.
  The bars are tested in the timeline (the text, *Mark as read*, *Jump to present*). Code
  checks: ktlint, detekt, Konsist.
- Known limitations: a card shows a spinner while it is sent, not how far it is: the upload
  reports no progress to the message field. The tray is the room's while it is open; leaving
  the room empties it. *New messages below* gives no count, which the timeline does not have.

## 1.12.35-intercom.16

- **Opening a menu or dialog in a call no longer reshuffles the call.** Since 1.12.35-intercom.14
  the call's menus and dialogs (the microphone's and camera's menus, the share dialog, the
  settings) use the whole window: the call's frame is given the window, and the call keeps itself
  in its place. But what decides the call's layout still saw the larger window: whether the call
  is a strip or a grid, how many tiles fit, where the grid starts. So the tiles were laid out anew
  while the menu was open and jumped back when it closed; in a call lower than 600 pixels, the
  usual call above the chat, the strip even became a grid. Now everything the layout reads keeps
  the call's own size while the window is lent, and the call is held in its place from the moment
  the menu asks for the window, before the frame grows, so that already the first picture of the
  larger frame has every tile where it was, and so has the first one after it. Nothing in the call
  is loaded or laid out again. A test draws a call of twelve, plays the host growing and
  shrinking the frame, and compares every picture drawn on the way with the one before.
- **The microphone's and camera's menus are tidier.** The devices sat on a lighter band of their
  own, so the space under a section's name ("Speaker") and between the sections showed as dark
  bands; they are on the menu's own background now, and the first device is closer to its
  section's name. A long device name is cut off with "…" and shown whole in its tooltip instead
  of running out of the menu or taking three lines; the list has a thin scrollbar of the menu's
  own; and the menu stays within the window, the list fading out at its lower edge while there
  is more below.
- **Mark as read keeps the "new messages since…" bar away** (labs *New timeline*). *Mark as
  read*, in the room or in the room list, moved the read receipt but not the fully read marker,
  which the bar and the line in the timeline go by: on the next visit both were back. It moves
  both now, and a *Mark as read* that failed is sent again.
- **What you have read is kept more reliably** (labs *New timeline*):
  - it is kept when Lattice quits, restarts for an update, reloads or crashes, not only when you
    go to another room, and leaving a room right after reading still marks it read;
  - messages are no longer marked read while the window is visible but not focused;
  - in a room short enough to fit on the screen, what you see is now marked read;
  - seeing a gallery marks all its pictures read, also pictures added while it is open;
  - no stray "New" line when only reactions, edits, call joins or your own messages came after
    it, and the count on the jump-to-latest button counts only messages.
- **Restart to update always restarts.** While a file was uploading or a call was running, the
  click did nothing: the page asked to stay open, and the restart was dropped. It goes ahead now;
  the upload stops and the call ends.

Checked: the call's unit and browser tests (1,541), among them a call of twelve drawn while a
menu takes the window and gives it back, picture by picture, and a low call above the chat; the
device menus in their stories (sections, a long name, many devices); the timeline's and the
notifications' tests (524), each fix with a test that failed before it; the order of the call's
frame and the window (19); the updater's tests (26), restarting while a page holds its window
open among them; `SHA256SUMS` of all four files; the version, the new code and the absence of
build paths in both archives. Not checked: the app and the Windows installer were not started;
the attachment tray's new Playwright specs were not run against a homeserver.

## Android 26.11.1-intercom.16

| The update card | When an update does not install |
| --- | --- |
| ![A dark card with the Lattice mark: "Lattice 26.11.1-intercom.14 is ready", two points of what is new, More, Later and a filled Update button; below it the same card while downloading, with a progress bar at 40 %](https://raw.githubusercontent.com/c4g7-dev/InterCom/android-v26.11.1-intercom.16/docs/images/android-update-card.png) | ![The card "Lattice update failed" with the hint about Samsung Auto Blocker, a filled button Open security settings, Close and Try again](https://raw.githubusercontent.com/c4g7-dev/InterCom/android-v26.11.1-intercom.16/docs/images/android-auto-blocker.png) |

<sub>Drawn from the app's own previews, with made-up text.</sub>

`android-v26.11.1-intercom.16`, based on Element X Android 26.11.1. Call library 0.1.2-intercom.8, RTC core
0.5.0-intercom.5. Released together with the desktop's 1.12.35-intercom.16.

- **Updating from the dialog at the start no longer ends in "The update was cancelled".** Tapping
  *Update* in the dialog that comes up when Lattice is opened could fail every time, also with
  Samsung's Auto Blocker turned off, while the same update from the settings went through. Three
  things were wrong, all in what happens when an update is asked for more than once:
  - Every new attempt threw away the attempt before it, and Android's "aborted" for the old one
    was taken for the new one's. The dialog then said the update was cancelled and offered *Try
    again*, which threw away the attempt that was in fact running, and so on. Android's answers
    are now taken for the attempt they name; an old attempt's answer changes nothing.
  - When Android asked to confirm and you came back without an answer, *Try again* started over
    and dropped the question. It now shows Android's question again. And an update that Android
    is already installing, which takes a while for a file of this size, is waited for instead
    of being called "not confirmed" after ten seconds.
  - When the app is opened it looks for releases, and an update asked for in that moment did
    not start at all: the dialog waited at "Starting the download". It now waits for the look
    and then runs. A second tap on *Update* is no longer a second update, and the dialog no
    longer goes away and comes back while the app looks.
  The dialog never did the updating: it shows what the updater does, and hiding it, or leaving
  the app, stops nothing. That is now a test. Android's status and message for every attempt
  are in the log (`adb logcat -s InterComUpdate`), with the attempt they belong to.
- **The dialog is a card in Lattice's look**, like the desktop's: dark and raised, round corners,
  the Lattice mark, "Lattice <version> is ready", the first points of what is new with *More* for
  the rest, one filled *Update* button and a quiet *Later*. While it downloads, the progress is a
  bar in the card, and *Hide* puts it away; the notification goes on showing how far it is. A
  failure, and what is new after an update, are the same card.
- **Mark as read takes the "new messages" line with it.** *Mark as read* in the chat list (press
  and hold a chat), in a chat's settings and in a notification only sent a read receipt: the chat
  stopped counting as unread, but the line above the first new message, and the button that jumps
  to it, came back at the old place on the next visit. They follow another marker, the fully-read
  marker, which stayed where it was. It now moves to the newest message as well. *Mark as read* in
  the chat itself did the opposite, the marker without the receipt, so a chat marked read away from
  its newest message stayed unread in the list; it now sends both.
- **The buttons of the message field are in the middle of the field, for real this time.** The
  attachment button, the microphone or send button and the emoji were below the middle on phones
  whose field is taller than the font size suggests, a Samsung with its own font or a larger
  font among them. The app measured the field but believed the measure only when it was close
  to what it expected, and otherwise went by the expectation. It now goes by the field as it is.
  A test lays the message field out and compares the middles of the three buttons with the
  field's, to one dp, at font sizes from 85 to 200 %, and with three lines of text with the middle
  of the last line.
- **How long you stay alone in a private call can be chosen**: in a call, settings → Preferences →
  *Alone in a private call*: 3, 5 or 10 minutes, or never. Five minutes until you choose. A
  change during the countdown starts it over.
- **Not tested on a phone.** Nothing of this release was tried on a phone before it was
  published, and the failed update of 26.11.1-intercom.15 could not be reproduced here: the
  cause was found by reading what the updater does when an update is asked for twice, and each
  of the three faults now has a test, as has the answer about a new attempt that comes before the
  app has finished handing it over. What Samsung's Auto Blocker itself answers is still not
  known. The message field's test lays it out with the fonts of the test environment, not a
  phone's: it shows that the buttons follow the field as it is laid out, not what a particular
  phone's font measures. *Mark as read* is tested against a stand-in for the Matrix SDK; that the
  server moves the marker and the chat then shows no line was not tried. What passes: the
  tests of the parts of the app this release changes (the updater, the message field, the chat
  list, a chat and its settings, notifications, calls; about 1,800), the call library's tests,
  and the code checks (ktlint, detekt, Konsist, and Android lint of the updater and the message
  field). The APK was checked for the unchanged package name, version code 2026110136 and the
  signing certificate of every release so far, so that it installs over 26.11.1-intercom.15.
- Known limitations: a refused microphone still ends the call with a way to the settings. A call
  that joins without a microphone needs another kind of background service on Android 14, and a
  mistake there stops the call from starting at all; it waits for a phone to try it on.

## 1.12.35-intercom.15

| Attachments wait above the composer | The mark while it loads, connects, and beside who speaks |
| --- | --- |
| ![Three pictures and a file as cards above the composer, each with its name, size and a button to take it out, and a line of text being typed](https://raw.githubusercontent.com/c4g7-dev/InterCom/v1.12.35-intercom.15/docs/images/attachment-tray.png) | ![The Lattice icon and its three animations side by side](https://raw.githubusercontent.com/c4g7-dev/InterCom/v1.12.35-intercom.15/docs/images/lattice-marks.png) |

<sub>The tray is the real component with made-up files; the marks are drawn from the icon set.</sub>

- **InterCom is now Lattice.** A new name and a new icon: three bars between two rows of dots on
  a near-black tile. The window, the tray, the settings tab, the update texts, the sign-in
  screen, the installer and its shortcuts say Lattice. Nothing else changes with the update: you
  stay signed in, and your settings, sessions and sound files stay where they are
  (`~/.config/InterCom`, `%APPDATA%\InterCom`). The program file is still `intercom` on Linux (a
  link `lattice` sits beside it) and `InterCom.exe` on Windows, in the same place, so launchers,
  key bindings, pinned icons and autostart go on working. Version numbers still read
  `1.12.35-intercom.N`, because every install compares them and older ones read nothing else.
  The themes are shown as *Lattice Dark* and *Lattice Light*; a theme you chose stays chosen.
- **Windows shortcuts.** The installer renames the Start menu shortcut and the desktop shortcut
  (if you kept it) to "Lattice", and the entry under *Apps* reads "Lattice". An icon pinned to
  the taskbar keeps working with the new icon; its tooltip says "InterCom" until you pin it
  anew. The installer's script was read line by line and the installer was built, but it could
  not be run where the release was made.
- **Attachments wait above the composer.** Pictures and files that you paste, drop on the room
  or add with **+** no longer open a dialog: they appear as cards above the composer, a
  thumbnail for pictures and videos, name and size for other files, and you go on typing.
  **Enter** sends them all. Pictures go as one gallery with your text as the caption; other
  files, or pictures and files together, go first and your text follows as a message. ✕ takes
  one out, **Esc** empties the tray (with an empty tray it cancels a reply, as before), and
  Backspace in an empty composer takes out the last one. While they upload, each card shows how
  far it is; one that failed stays, to be sent again or taken out. Each room and each thread
  has its own tray, kept while you look at another room and gone when the app closes. Files
  larger than the server takes are refused as before, and in an encrypted room the files are
  encrypted as before.
- **The mark moves where something is on its way**: its bars rise and fall in the small window
  of an update at the start and while the app loads and signs in; a light goes round a ring of
  dots while a call is being joined; and three moving bars stand beside the name of whoever
  talks in a voice channel's list of people. With reduced motion they stand still.
- **One notice of an update, where the call's panel is.** An update used to be told twice: by a
  toast at the top left, half of which could lie under a call, and by a bar with a blue line and
  a blue button over the user panel. Now there is one card over the user panel, drawn as the
  panel is: the mark, "Lattice … is ready" with a line of what is new, **Later** and
  **Update**; while it downloads, the same card shows the progress in a bar of its own. In a
  narrow room list it leaves out the line of what is new, and at the width of the rail it is
  the mark and the button. *Later* puts it away until the next release or the next start; the
  update button in the rail, with its red dot, stays.
- **Toasts are never under a call.** Other notices at the top left (an incoming call, a
  verification request) were drawn under the call where the two met. They are over it now, and
  dialogs and menus are over both, whichever was opened first.
- **The Expand button on a large tile works again after clicking a tile.**
- **Tray icon on Linux**: the mark alone, in white. Start with `INTERCOM_TRAY_ICON=colour` for
  the app's icon on a light panel.
- **Release files under both names.** `Lattice-<version>-linux-x64.tar.gz` and
  `Lattice-Setup-<version>-x64.exe`, and the same two as `InterCom-…`, which the updater of
  1.12.35-intercom.14 and older looks for; all four are in `SHA256SUMS`. Lattice takes the
  `Lattice-…` file and falls back to the other.
- **Ready for the repository's new name.** The releases stay at `github.com/c4g7-dev/InterCom`
  for now: older installs take files only from addresses under that name. This release also
  accepts `github.com/c4g7-dev/Lattice`, so the repository can move once installs are this new.
  The forks with the code are `lattice-element-web`, `lattice-element-call` and so on already.

Checked: the unit tests of the updater (both file names, both repository names), of the update card (Later, the line
of what is new, the progress), of the order in which toasts, calls and dialogs are drawn, of the tray
(what Enter sends for pictures, files and both, removing, the size limit, progress, one tray
per room and thread) and of the marks; the desktop, call and web test suites that the changes
touch; `SHA256SUMS` on a fresh download of all four files; the version, the name and the
absence of build paths in both archives. Not checked: the app and the Windows installer were
not started, so the renamed shortcuts, the tray icon and the keyring on Linux are verified by
reading the code only; the tray was not driven end to end against a homeserver (its Playwright
specs were updated but not run); in the labs rich-text composer, Enter with files and no text
is untested (the send button works).

## Android 26.11.1-intercom.15

| The new icon | Alone in a call | Loading |
| --- | --- | --- |
| ![The Lattice icon as a launcher icon, round, and as a themed icon: three bars between two rows of dots](https://raw.githubusercontent.com/c4g7-dev/InterCom/android-v26.11.1-intercom.15/docs/images/android-lattice-icon.png) | ![A call with the notice "You're alone in this call · disconnecting in 5:00" and the buttons Stay and Leave now; the camera button carries a red badge](https://raw.githubusercontent.com/c4g7-dev/InterCom/android-v26.11.1-intercom.15/docs/images/android-call-alone.png) | ![The loading animation standing still, dark and light, and below it the ring of dots of a connecting call and the bars of somebody speaking](https://raw.githubusercontent.com/c4g7-dev/InterCom/android-v26.11.1-intercom.15/docs/images/android-lattice-loading.png) |

<sub>The icon is drawn from the icon set, the rest from the app's own previews, with made-up people.</sub>

`android-v26.11.1-intercom.15`, based on Element X Android 26.11.1. Call library 0.1.2-intercom.7, RTC core
0.5.0-intercom.5. Released together with the desktop's 1.12.35-intercom.15.

- **InterCom is now called Lattice.** The app has a new name and a new icon: three bars between
  two rows of dots, on near-black. It is the same app: this update installs over InterCom, you
  stay signed in, and your chats, settings and notifications are as they were. The name, the
  launcher icon (also round, and as a themed icon on Android 13 or newer), the small icon of
  notifications, the first screens, the settings ("Lattice updates"), the About page and the
  ringtone's name ("Lattice ringtone") changed. The version still reads `26.11.1-intercom.15`,
  and the releases are still at `github.com/c4g7-dev/InterCom`.
- **A loading animation of its own.** The icon's bars rise and fall while Lattice starts: on the
  splash screen (Android 12 or newer move it, older versions show it still), while your session
  is restored, where there was an empty screen, and while a room is being opened. With Android's
  animations turned off it stands still.
- **Alone in a private call, you are not thrown out at once.** When the other person left a call
  in a direct chat, the call ended on the spot. Now you stay for 5 minutes, with "You're alone in
  this call · disconnecting in 4:59" on the call screen, and can tap *Stay* to start the time
  over or *Leave now*. If the other person comes back the countdown goes away; if nobody does
  you are disconnected, and Lattice tells you so the next time you look at it: "You were
  disconnected because you were alone in the call." This is for calls in direct chats only: in
  a room's call or a voice channel you can stay alone for as long as you like, and a call that
  nobody has answered yet rings as before. The time cannot be changed on Android yet.
- **A camera that cannot be used says so.** The camera button showed "off" also when Android had
  refused the camera. Now it shows the camera with a small red badge when the permission was
  refused (a tap asks again, or leads to the settings where Android no longer asks; back from
  the settings the button is usable at once) and when the phone has no camera, where it does
  nothing and says "No camera found".
- **While a call connects**, the icon's ring of dots turns above "Connecting…", and somebody who
  is speaking has three moving bars beside their name in place of the microphone.
- **Updates keep working across the new name.** The APK is published twice, as
  `Lattice-Android-<version>-arm64-v8a.apk` and under its old name
  `InterCom-Android-<version>-arm64-v8a.apk`: InterCom 26.11.1-intercom.14 and older look for
  the old name only, and find this release as they found the ones before. From this version on
  the app takes either name, and is prepared for the repository being renamed later. InterCom
  26.11.1-intercom.7 and older still reach 26.11.1-intercom.14 through
  `android-v26.11.1-intercom.9` first, and this release from there.
- **Not tested on a phone.** Nothing of this release was tried on a phone or in a real call
  before it was published. Unit tests cover which files and addresses the updater accepts
  (with the rules of 26.11.1-intercom.14 written out as a test of their own), the countdown
  when alone, what ends and restarts it and that a room's call is never left, the camera's
  states, and the timing of the animations; the RTC core's change has a test of its own. The
  APK was checked for the unchanged package name, version code 2026110135 and signing
  certificate, which is what lets it install over InterCom. How the new icon and the splash
  animation look on a real launcher, and the countdown in a real call, are the least certain.
- Known limitations: a refused microphone still ends the call with a way to the settings (a
  call without a microphone needs a different kind of background service on Android 14, which
  is not done yet). With another device of your own in the same call, being alone is noticed
  once the call's media shows only your devices. The logcat tags (`InterCom`, `InterComCall`)
  and the package name `com.c4g7.intercom.android` keep the old name.

## 1.12.35-intercom.14

| The share dialog over the whole window | The connection card of the call strip |
| --- | --- |
| ![The dialog "Share your screen" in two columns over the dimmed app: presets as cards, resolution and frame rate, and the audio sources in groups with a search](https://raw.githubusercontent.com/c4g7-dev/InterCom/v1.12.35-intercom.14/docs/images/share-dialog.png) | ![A card over the user panel: Voice connection, Good, ping 30 ms with a graph, packet loss, jitter, server, transport, encryption, microphone, screen share, Open diagnostics](https://raw.githubusercontent.com/c4g7-dev/InterCom/v1.12.35-intercom.14/docs/images/connection-card.png) |

| Calls in the timeline | The share button, in two parts |
| --- | --- |
| ![Four call tiles: a running call with faces, a clock and Join; a ringing one with Decline and Accept; Call ended · 6 s; Missed call with Call back](https://raw.githubusercontent.com/c4g7-dev/InterCom/v1.12.35-intercom.14/docs/images/call-tiles.png) | ![The call's controls: microphone, camera, the share button with the chevron of its settings beside it, leave](https://raw.githubusercontent.com/c4g7-dev/InterCom/v1.12.35-intercom.14/docs/images/share-button.png) |

<sub>Taken against a made-up homeserver: the people and messages do not exist.</sub>

- **The call's dialogs use the whole window.** The call is a frame in a part of the window, and
  its dialogs were as small as that part: with the call above the chat, "Share your screen" was
  a strip with a scrolling list inside a scrolling dialog. Now a dialog of the call (the share
  dialog, the audio sources of a running share, the call's settings, the reactions and the
  report dialog, and the menus of the microphone and the camera) is laid over the whole InterCom window, with the app dimmed behind it. The call
  itself stays where it is and goes on: nothing is loaded again, and the video keeps its size.
  Escape closes the dialog wherever the focus is, the keyboard stays inside it while it is open,
  and the dialog follows the window when it is resized. A call in a window of its own (the
  pop-out), in a browser tab or in another Matrix client shows its dialogs inside itself as
  before.
- **A new "Share your screen" dialog**, up to 880 × 680 and in two columns where there is room.
  On the left, what to optimise for as three cards (*Text / sharp*, *Motion / smooth*, *Low
  bandwidth*), the resolution, the frame rate (the preset's, or 15, 30, 60, 120), and *Advanced*
  (codec, bitrate, any frame rate) folded away. On the right, *Share audio*: *No audio*, *System
  audio* or *Chosen sources*. The sources are in groups (*Apps and outputs* with the
  applications playing into each output, *Share inputs*, *Input devices*, and what was chosen
  once and is not there now), with a search that also finds an output by an application
  playing into it, *All* and *None*, and a volume and a mute for every chosen source. Only the
  dialog scrolls, never a list inside it. A line at the bottom says what the share will be
  ("Text / sharp · Auto (max 1440p) · 30 fps · 2 audio sources") next to **Share screen**. In a
  narrow window the columns become one.
- **The share button shares at once.** It has two parts now, like the microphone and the
  camera: the button starts a share with the settings of the last one and goes straight to the
  system's screen picker; the chevron beside it opens the dialog. The first time on a device
  there is nothing to go by yet, so the button opens the dialog. While sharing, the button stops
  the share and the chevron opens the audio sources of the share (the separate loudspeaker
  button is gone). The same two parts are in the user panel's *Voice connected* strip.
- **What is remembered**, in the app's profile on the device, over restarts: preset,
  resolution, frame rate, codec and bitrate, where the audio comes from, and the chosen sources
  with their volumes. Before anything was chosen the audio is the system's on Windows and macOS
  and none on Linux, where the screen picker has no sound to give and the outputs are chosen in
  the dialog.
- **A chosen source that is gone does not stop a share.** If an output or input of the last
  share is not there any more (a headset unplugged, a virtual output not created yet), the share
  starts without it and a notice says "Sharing without …: not available right now". The source
  stays chosen and is used again when it is back.
- **Ctrl+Shift+S** starts or stops the share, in the call and in the app's window during a
  call, and so does `intercom --toggle-screenshare` from the command line, next to
  `--toggle-mute` and the others, for a key binding of the desktop.
- **A ringtone and a ringback of InterCom's own.** A call coming in rings with four soft notes
  going up and a rest; while your own call rings the other side you hear two slower, quieter
  notes. Both are worked out from sine waves by the same script as the other sounds
  (`apps/desktop/intercom/gen-sounds.py`), with nothing sampled from anywhere, and they replace
  Element's ring and ringback. What silenced the ring before still silences it: the
  notification settings and the silence button of the call. Your own `ringtone` and `ringback`
  files (`.ogg`, `.mp3`, `.wav`, 2 MB at most) in `~/.config/InterCom/sounds/` (Windows
  `%APPDATA%\InterCom\sounds\`) replace them after a restart. The files are in
  `element-web/apps/web/res/media/intercom/`; the Android app will use the same ones.
- **Alone in a private call, you are not thrown out at once.** When the other person left a
  one-to-one call, the call ended on the spot. Now you stay for 5 minutes, with a countdown in
  the call ("You're alone in this call · disconnecting in 4:59") and in the user panel, and can
  press *Stay* to start it over or *Leave now*. If somebody comes back the countdown goes away;
  if nobody does you are disconnected and told why. The time can be set to 3, 5 or 10 minutes or
  never in Settings → InterCom → Calls. This is for the calls of private rooms (a conversation
  with one person, an invite-only room). Voice channels and the calls of public rooms are not
  affected: you can sit in one alone for as long as you like. Being alone before anybody
  answered does not count. Checked with unit tests; not in a real call.
- **Calls in the timeline are one tile each, in InterCom's look.** A call shows as a filled tile
  with a coloured phone: green and gently pulsing while it runs, with who is in it (up to four
  faces and "+N"), a running clock and a Join button ("In call" and Leave when you are in it);
  shaking while it rings; grey with "Call ended · 4 min" afterwards; red for a missed or
  declined call, with *Call back* on a missed one. A call that used to appear twice ("Voice
  call" and right under it "Call started") is now a single tile: two tiles of one caller in one
  room within 30 seconds are taken for the same call. The same in the labs "New timeline", in
  both themes, and still with reduced motion.
- **The signal bars say how good the connection is, and open its details.** The bars in the call
  strip at the bottom left were all lit while connected and that was all. Now they show three
  green bars for a good connection (ping under 120 ms and under 2 % of packets lost), two amber
  ones for a fair one (under 250 ms and 6 %) and one red one for a poor one or while the call
  reconnects. A click on the bars or on "Voice connected" opens a small card, as in Discord:
  ping now, its average and a graph of the last minute, packet loss sent and received, jitter,
  the media server's name, whether the media goes over UDP, TCP or a TURN relay, whether the call
  is end-to-end encrypted, the microphone's codec and bitrate and, while you share, the share's
  size, frame rate and bitrate. "Open diagnostics" shows the overlay of Ctrl+Alt+D. Escape, a
  click elsewhere or another click on the bars closes the card; the room's name under it is still
  the way back to the call. The figures are the ones the call reads for its log anyway: closed,
  the call tells the app only the quality, when it changes; open, once a second. No address and
  no identifier leaves the call for it. Checked with unit tests on both sides and in Storybook;
  not yet against a real call, so the transport and server rows are the least certain.
- **Leaving a call plays one sound.** In a private call the leave chime used to play twice,
  once for you and once for the other person; now the end of a call is a single chime whichever
  side hangs up. Your own other devices, someone joining from a second device and a connection
  that drops and comes straight back no longer chime at all. A chime for somebody else now
  comes 0.6 s after the change, so that a membership that flickers is silent.
- **New join and leave sounds**: two soft notes going up when someone joins and the same two
  coming down, a little quieter, when someone leaves. They are shorter and rounder than before
  and match the ringtone. The Android app uses the same files.
- **A microphone or camera that is not there says so, the same everywhere.** The call's controls
  greyed out a microphone and a camera that the machine does not have, while the user panel still
  offered a working "Camera" button and a normal microphone. Now there are four states, and the
  call's buttons, the lobby, the device menus and the user panel show the same one: on, muted
  (the struck-through icon), *no device* and *access blocked* (the device's own icon with a small
  red no-entry badge). The button of a device that is not there can be focused and says why ("No
  microphone found", "Camera access blocked — check system settings") and does nothing. The call
  knows and tells the app; without a call the app looks for a microphone itself. A device that is
  plugged in or allowed shows at once. Your mute is not touched by it: joining a call without a
  microphone no longer leaves you muted. "Share screen" in the user panel is likewise off, with
  the reason, where no screen can be captured, and the speaker can be picked in the call's
  microphone menu without a microphone.
- **The call strip of the user panel fits a narrow room list.** With the room list narrow the
  words of its buttons were cut off ("Share scree"). Now the buttons are their icons there, as
  high as before and as wide as each other, with their names in the tooltip, and the words come
  back when there is room for them. "Voice connected" and the room under it end in an ellipsis
  instead of pushing the leave button out, and the name beside the microphone and deafen
  buttons gives way before the buttons do. Measured from 184 to 384 px of panel width.
- The call's dialogs are drawn as the app's: one surface with a hairline and a 16 px radius
  instead of the translucent frame, and a neutral backdrop.
- How the overlay works: the call asks the app (`io.intercom.overlay`), the app gives the
  call's frame the size of the window and says where the call was; the call draws itself at
  that place and leaves the rest of its frame see-through. Diagnostics: `call_overlay` (app),
  `host_overlay`, `quick_share`, `quick_share_missing` (call).
- Checked with unit tests in both forks (the overlay's state on both sides, the share button's
  decisions, the dialog's grouping, search and selection, the device states, the leave-sound
  rules, the alone countdown, the call tiles), in Storybook, and on screenshots of the web app
  in a headless browser against a made-up homeserver, with a stand-in for the call where a
  media server would be needed. The desktop app itself was not started, and nothing was tried
  in a real call: the system's screen picker after Ctrl+Shift+S or `--toggle-screenshare`
  while the window is in the background, and the sounds by ear, are the least certain.

## Android 26.11.1-intercom.14

| InterCom's look | Update available | What's new |
| --- | --- | --- |
| ![The chat list in InterCom's dark theme: near-black, with the accent on the button for a new chat](https://raw.githubusercontent.com/c4g7-dev/InterCom/android-v26.11.1-intercom.14/docs/images/android-theme.png) | ![The settings beginning with "Update available, InterCom 26.11.1-intercom.14" and a red dot](https://raw.githubusercontent.com/c4g7-dev/InterCom/android-v26.11.1-intercom.14/docs/images/android-update-settings.png) | ![The dialog "InterCom 26.11.1-intercom.14 is available" with what is new in it and in the release before](https://raw.githubusercontent.com/c4g7-dev/InterCom/android-v26.11.1-intercom.14/docs/images/android-update-dialog.png) |

<sub>Drawn from the app's own previews, with made-up people and text.</sub>

`android-v26.11.1-intercom.14`, based on Element X Android 26.11.1. Call library 0.1.2-intercom.6, RTC core
0.5.0-intercom.4. From this release on, Android and the desktop are released together and carry
the same InterCom revision: this is revision 14 on both, and there is no Android
26.11.1-intercom.8 to .13.

- **Updates are found within minutes.** While InterCom is on screen it looks at the releases
  feed of this repository: when the app is opened or comes back to the screen, when the network
  returns (once a minute at most), and every half hour. The feed is asked for with the ETag of
  its last answer, so nothing is downloaded while nothing was released. The releases themselves
  are asked for from the GitHub API only when the feed's Android releases changed, and every
  six hours whatever the feed says: the API allows an address without a login 60 requests an
  hour and counts unchanged answers too. The check every twelve hours in the background stays.
- **A red dot and "Update available".** While a newer release is known, your picture at the top
  of the chat list, which leads to the settings, has a red dot, and the settings begin with
  *Update available · InterCom <version>*, which opens *InterCom updates*.
- **What's new.** The dialog that offers an update, and *InterCom updates*, show the notes of
  the release and of every release between it and the one that runs, newest first. After an
  update InterCom shows *What's new in InterCom <version>* once when it first opens as the new
  version; *Show what's new after updates* (on) in *InterCom updates* turns that off. The notes
  are the text of the GitHub releases, drawn as text and lists: HTML in them is not
  interpreted, pictures are not loaded, and a link is its text.
- **When an update does not install, InterCom says what to do.** On Samsung phones: "Samsung
  Auto Blocker may be blocking app installs: Settings → Security and privacy → Auto Blocker →
  off, then try again", with a button that opens Auto Blocker where the phone gives a way in,
  and the security settings otherwise. This also comes up when Android asked to confirm the
  update and you are back in InterCom ten seconds later with nothing installed, and for an
  automatic installation that Android refused. Too little storage, a phone the release does not
  run on and another build being installed have hints of their own. The installer's status code
  and message are written to the app's log (`InterComUpdate`).
- **InterCom's look.** The app is drawn in InterCom's colours: near-black neutral surfaces a
  step apart (`#0a0a0c`, `#101013`, `#151518`), hairlines (`#202025`) and one accent,
  `#6875f5`, for what is selected, unread or actionable, in place of Element's green; green
  stays for "speaking" and success, red for muted, leave and errors. The light theme has the
  desktop's light values. The colours are set where every screen reads them from, so nothing
  was restyled screen by screen.
- **Pictures sent together are one gallery**, as on the desktop: consecutive pictures of one
  sender, within two minutes of each other or marked as one batch, with nothing between them,
  are shown as one grid of up to five tiles with "+N" on the last. A tap opens the viewer, which
  pages through the pictures of the gallery. A reply, a picture with a caption or with
  reactions (other than the first), and a picture that failed to send stay messages of their
  own. What you do to the gallery (a reaction, a reply, removing it) is done to its first
  picture.
- **Several pictures at once.** The picker lets you choose several items. They are sent as one
  message each, so every client shows them, and pictures are marked as one batch
  (`io.intercom.gallery`), which InterCom on the desktop and on Android shows as one gallery
  however long the uploads took. A caption goes with the first.
- **Deafen in calls**, next to the microphone: nobody is heard, voices and shared screens'
  audio alike, and your microphone is muted with it. Undeafen brings the microphone back as it
  was; unmuting while deafened also undeafens, as on the desktop.
- **Mute and deafen are kept across calls.** The next call is joined as the last one was left:
  muted, deafened or neither, shown from the first screen.
- **InterCom's own sounds in calls**, the desktop's: the chimes for somebody joining and
  leaving in place of Element's, cues for your own mute, unmute, deafen and undeafen, and the
  ringback while a call you started rings. While you are deafened only your own cues are
  played. Leaving, or a call ending, plays one leave chime, not one for you and one for the
  other person.
- **InterCom's own ringtone** for incoming calls, the same as on the desktop, in place of the
  phone's. Settings → Notifications → *Call ringtone* offers *InterCom ringtone*, *System
  default* and any other tone. It rings through the notification as before, so Do Not Disturb
  and the silent mode are respected as they were.
- **The buttons of the message field are on the line of the text.** The attachment button, the
  send or voice button and the emoji button sat below the centre of the field where the phone's
  font is larger, or has taller lines, than the default: they were lifted by a fixed distance
  that fits the default font only. They are now centred on a field of one line whatever its
  height, and stay on the last line when it grows; all three have a 48 dp touch target.
- **26.11.1-intercom.7 and older find this release as "26.11.1-intercom.9".** They read a
  revision of one digit only, so the same APK is also published as
  `android-v26.11.1-intercom.9`; installing it gives 26.11.1-intercom.14, which then follows the ordinary
  releases.
- **Not tried on a phone before release.** Unit tests cover the feed and when the API is asked,
  the notes, the hints, the palette and its contrast, how pictures are joined into galleries,
  the batch mark and the encryption of its files, the ringtone's channel, the composer's
  measures, and in the call library deafen, what is kept across calls and when a cue is
  played. The pictures of a batch are uploaded by InterCom itself (the SDK's own sender has no
  place for the mark): they appear in the chat when their upload is done, not while it runs,
  and if one cannot be sent this way the rest is sent the ordinary way, unmarked. How Samsung's
  Auto Blocker answers the installer is not known for certain, so the hint is shown for every
  refusal on a Samsung phone that has no other explanation.
- Still to come: distinct states for a microphone or camera that is missing or not permitted
  (today a refused microphone ends the call with a way to the settings), and staying in a call
  with one person for a while after they left.

## 1.12.35-intercom.13

| The update button in the rail, with what is new | After the update |
| --- | --- |
| ![A download arrow with a red dot above the settings; beside it a card: InterCom 1.12.35-intercom.13, Ready to install, What's new, Click to restart and update](https://raw.githubusercontent.com/c4g7-dev/InterCom/v1.12.35-intercom.13/docs/images/update-rail.png) | ![The dialog "What's new in InterCom 1.12.35-intercom.13" with the release notes, All release notes and Got it](https://raw.githubusercontent.com/c4g7-dev/InterCom/v1.12.35-intercom.13/docs/images/whats-new.png) |

<sub>Taken against a made-up homeserver: the people and messages do not exist.</sub>

- **A release reaches a running InterCom within minutes.** It looks every five minutes, and when
  you come back to the window, the computer wakes up or the network returns, instead of every
  six hours. *Check for updates every few minutes* in Settings → InterCom (on by default) turns
  this off.
- **An update button in the rail of spaces**, above the settings: a download arrow with a red
  dot while a newer release is available, downloading or ready, and nothing while InterCom is up
  to date. A ring around it fills with the download. Pointing at it (or focusing it) opens a
  card with the version, where the update stands, and what is new in it.
- **One click updates.** On a ready update the click installs it and restarts InterCom. While it
  is still downloading or being checked, the click is remembered: InterCom installs and restarts
  by itself as soon as the file is verified, with no second click. After a failure the click
  tries again; for an install that cannot replace itself it opens the release page. The status
  bar, the dot in the user panel, the settings and the tray show the same state as before.
- **What's new.** The card of the update button and Settings → InterCom show the release notes
  of the update that is offered, of every release since the one that runs if several were
  skipped, newest first. After an update, InterCom shows "What's new in InterCom" with the version
  once, with *Got it* and a link to all release notes; *Show what's new after updates* in
  Settings → InterCom turns that off. The notes are kept with the last check, so they are there
  without a connection. They are shown as text and lists: no HTML of the notes reaches the
  page, pictures are left out, and links open in the browser.
- The tooltip of the settings in the rail names the InterCom version that runs.
- **The "Jump to present" bar belongs to the dark interface.** It sat right on the composer in a
  lighter grey with a solid accent button. Now there is a gap between it and the composer, its
  surface is the room list's (darker than the timeline) with a hairline around it, the text is
  the secondary grey, and the button is a raised dark surface with the accent only in its
  words. The small arrow and the bar "N new messages since … · Mark as read" at the top are
  drawn the same way; the top bar is no longer a solid accent block.
- **The button of those bars is never cut off.** In a narrow column (a small window with the
  right panel open) the text gave way too late and the button ran out of the bar. Now the text
  goes first, then the button's words, and the arrow stays. The bars measure the timeline's
  column, not the window. A cut-off button could be reproduced only in a column narrower than
  about 140 px; it was measured from 600 px of window up, with the right panel open and closed.
- How it asks: the releases feed of github.com with the ETag of the last answer, one small
  request that is answered "304" with no body while nothing was released (once a minute at most
  for the window, a wake-up and the network). Only when the feed changed, and every six hours
  regardless, are the releases themselves asked for from GitHub's API.
- Why the feed: the API allows an address without a login 60 requests an hour, and, measured,
  counts an unchanged ("304") answer against that as well (its documentation exempts them only
  for requests with a login). Polling the API every five minutes would use 12 of the 60, shared
  by everything behind the same address. The feed is not part of that limit.
- When GitHub refuses for too many requests (403 or 429), InterCom leaves it alone until the
  time it names (`Retry-After`, or `x-ratelimit-reset`), a quarter of an hour if it names none
  and two hours at most. *Check now* says "too many requests, try again in N min" instead of
  "in an hour".
- Diagnostics: `update_check` records say what asked (`reason`: `launch`, `startup`,
  `interval`, `focus`, `online`, `resume`, `recheck`, `manual`, `click`), looks at the feed are
  records with `probe: true`, and a refusal carries `rateLimitedForMs`.
- Checked with unit tests and on screenshots of the web app in a headless browser, against a
  made-up homeserver and a stand-in for the desktop app's updater; the desktop app itself was
  not started.

## 1.12.35-intercom.12

| Far back: the bar on the composer | Unread above: the bar along the top |
| --- | --- |
| ![You're viewing older messages, with Jump to present, on the composer](https://raw.githubusercontent.com/c4g7-dev/InterCom/v1.12.35-intercom.12/docs/images/jump-far.png) | ![24 new messages since 15:05, with Mark as read, along the top of the timeline](https://raw.githubusercontent.com/c4g7-dev/InterCom/v1.12.35-intercom.12/docs/images/jump-unread.png) |

<sub>Taken against a made-up homeserver: the people and messages do not exist.</sub>

- **The way back to the newest messages is Discord's.** Element's round button with a chevron,
  its unread badge and the small ✕ under the button at the top are gone, in the classic timeline
  and in the labs "New timeline" alike. Far back (more than one and a half screens above the
  newest message, or when the newest messages are not loaded at all) a slim bar sits on the
  composer: "You're viewing older messages", or "N new messages" when unread ones are below the
  view, and **Jump to present**. A little way up there is only a small arrow at the edge, with
  the count beside it when something unread is below. At the newest message there is nothing.
- **Unread messages above are a bar along the top**: "12 new messages since 14:32", which leads
  to the first of them, and **Mark as read**. Nothing is shown when nothing after the read marker
  counts as unread (only your own messages, say).
- **Escape works in the new timeline**: it marks everything read and jumps to the newest message,
  and Shift+Page Up jumps to the first unread one, as in the classic timeline. Both did nothing
  with the labs option on.
- The bars are read out by screen readers when they appear and when their count changes, have
  focus rings, and do not move with reduced motion.
- **The avatar in the user panel loads.** It showed a broken picture while Settings → Account
  showed it. Cause: the panel, and the list of people under a voice channel, drew Compound's bare
  avatar from a URL made once. When that one request was refused (on a server with authenticated
  media, by an access token that is renewed only after InterCom starts, or before the network is
  up) the picture stayed broken for good, as nothing showed the initial instead or asked again.
  Element's own avatars show the initial and load the picture again when the client reconnects,
  which is why the rest came back and the account settings, opened later, had it. Both now draw
  their avatars as Element does (`BaseAvatar`, the same media path), and a refused picture is in
  addition asked for again after 3, 10 and 30 seconds and then every two minutes. Reproduced
  against a made-up homeserver that requires authenticated media and refuses media for the first
  seconds: 1.12.35-intercom.11 kept the broken picture after the reconnect, .12 shows the initial
  and then the picture, with or without a reconnect.
- Checked on screenshots of the web app against a made-up homeserver with a long history, in both
  timelines; not tried in the desktop app itself.

## 1.12.35-intercom.11

- **A message you send stays in the timeline.** With the labs option "New timeline" on, a
  message could vanish from your own timeline the moment it was delivered (the other side got
  it), and nothing that arrived afterwards was shown until you left the room and came back.
  Cause: a sync with a gap (after some time offline or asleep, or when more arrived at once
  than one sync carries) replaces a room's live timeline, and the new timeline's view model
  did not follow: it stayed on the old one. A message being sent is drawn from the list of
  messages on their way, which held it, until its echo from the server moved it into the new
  live timeline, which the view model did not show. The gallery of .9 and the look of .7 had
  no part in it; the classic timeline handles the gap and was not affected. Found by sending
  into an encrypted conversation of a made-up homeserver after a sync with a gap: the message
  was drawn, then gone 0.2 s later when its echo arrived; with the fix it stays, in both
  timelines, as do pictures and galleries.
- The new timeline now loads the newest messages again after such a sync, or, when you are
  scrolled up reading history, stays where you are and lets you scroll on to what is new, as
  the classic timeline does.

## 1.12.35-intercom.10

- **The Linux self-update installs.** After .8 fixed removing install directories, the next check
  failed with "The archive does not hold an InterCom install": the updater checked that the new
  `resources/app.asar` is readable through Electron's file system, which treats `app.asar` as a
  directory and answers ENOENT. The check now goes through `original-fs` as well. The whole path
  (unpack, check, swap, replacing an older backup) was run under Electron 44's own `fs` against
  the real release archive before this release. Installs of .5 to .9 on Linux need this release
  installed by hand once; Windows was not affected.

## 1.12.35-intercom.9

- **Pictures sent together are one gallery again, in the new timeline too.** Pictures sent as one
  batch were shown one under the other. The gallery was only ever made by the classic timeline
  (`MessagePanel`); with the labs option "New timeline" on, rooms are drawn by a different
  component (`NewTimelinePanel` with its own view model), which knew nothing of galleries, so
  every picture got a row of its own and no `gallery_decision` was ever written to the
  diagnostics log. The new timeline now groups pictures the same way: while they are sent (local
  echo, then sent), after a reload, when older history is loaded and in encrypted rooms, also
  when a picture joins its gallery only once it is decrypted. The picture a link points at, or
  that is being edited, keeps a row of its own; the unread marker on a picture inside a gallery
  goes after the gallery.
- **The diagnostics say which timeline decided.** `gallery_decision` records have `panel`
  (`legacy` or `new`) and, where pictures are never grouped, the reason (`groupingOff`). A run of
  pictures is no longer cut in two in the log by the events without a tile that a call puts
  between them (only tiles count), and the list of what lay between is capped.
- **Mute and deafen sound softer**: their cues are an octave lower and quieter.
- **The user panel under the room list has no settings button any more**: the settings are on the
  rail of spaces. The button comes back, with its dot, only while an update waits to be installed.
- **"Move to" in a room's menu fits its content**: the submenu had a full menu's padding (20 px
  above, 16 px below) around its single "New section" row. It is padded to its rows now, and its
  first row is level with "Move to".

## 1.12.35-intercom.8

- **The self-updater works on Linux.** Every update from 1.12.35-intercom.5 on stopped after the
  download with `ENOTEMPTY: directory not empty, rmdir '…/intercom.new/resources'`: Electron's
  file system treats `app.asar` as a folder, so removing a staged or backed-up install failed.
  The updater now removes and moves install directories through Electron's unpatched
  `original-fs`. Installs of .5, .6 and .7 on Linux cannot take this release by themselves
  (their updater has the bug): install it once by hand, the updates after it work. Windows was
  not affected (its installer replaces the files).

## 1.12.35-intercom.7

InterCom looks and works like a place with channels: a rail of spaces, text and voice channels,
grouped messages, a near-black dark theme. Voice channels are dropped into with one click,
with sounds for coming and going, and a new release is installed when the app starts.

| A space with text and voice channels | Direct messages |
| --- | --- |
| ![A space open in InterCom 1.12.35-intercom.7](https://raw.githubusercontent.com/c4g7-dev/InterCom/v1.12.35-intercom.7/docs/images/app-channels.png) | ![Direct messages in InterCom 1.12.35-intercom.7](https://raw.githubusercontent.com/c4g7-dev/InterCom/v1.12.35-intercom.7/docs/images/app-direct-messages.png) |

| In a voice channel | The light theme |
| --- | --- |
| ![A voice channel with the people in its call and the panel of the call](https://raw.githubusercontent.com/c4g7-dev/InterCom/v1.12.35-intercom.7/docs/images/app-voice-channel.png) | ![The same space in InterCom Light](https://raw.githubusercontent.com/c4g7-dev/InterCom/v1.12.35-intercom.7/docs/images/app-light.png) |

<sub>Taken against a made-up homeserver: the people and rooms do not exist.</sub>

### Design

- **InterCom Dark is neutral and nearly black**, in three layers: the rail of spaces `#0a0a0c`,
  the room list `#101013`, the timeline `#151518`, with raised surfaces (composer, hover, menus)
  a step lighter each and hairlines `#202025` between them. The greys have no blue in them any
  more. The accent stays `#6875f5`. InterCom Light keeps its colours and gets the same layout.
- **The rail of spaces**: round 40 px icons that turn into rounded squares for the space that is
  open or pointed at, and a marker at the rail's edge (a dot for unread, longer when pointed at,
  full for the open space). The expanded panel is as before.
- **The room list is a list of channels**: the space's name on top, the search under it, quiet
  filter chips, small section labels, 34 px rows. A room has a `#`, a voice channel a speaker,
  a conversation with one person their avatar with its presence dot. Unread rooms have a bold
  name and a marker at the edge; the open room is marked by its surface.
- **Messages**: a sender's first message has a 40 px avatar and the time beside the name; the
  following ones keep the time in the gutter, shown when pointed at. Days are parted by a
  hairline with the date in small type. The actions of a message are a small rounded bar on its
  top edge.
- **The composer** is one rounded bar, with the upload button ("+") before the text and emoji
  and the menu after it.
- **Dialogs** have a hairline and a 16 px radius instead of the wide translucent frame, the
  members of a room are rows without rules between them, the panel under the room list is a
  card without a frame.
- **Calls**: the call's surface is the darkest, tiles have a 12 px radius, the name on a tile
  is a dark pill, and the ring around who speaks is green, like the ring in the room list.
- Radii: 6 px for small controls, 8 px for rows, buttons and menus, 12 px for cards, tiles and
  the composer, 16 px for dialogs.
- Checked on screenshots of the web app against a made-up homeserver, in both themes: the space
  and room list, direct messages, the timeline with grouped messages and the action bar, the
  composer, a voice channel with people in it, the member list, menus and settings. **Not
  looked at: the call view itself and the tiles** (the made-up server has no media server), and
  nothing was tried in the installed app.

### Voice channels

- **Made in a space.** A space's "+" menu and its context menu offer "New text channel" and
  "New voice channel". A voice channel can be joined by every member of the space (by anyone,
  if the space is public) and needs no invitation.
- **One click joins, without the lobby.** It did show the lobby before, despite what
  1.12.35-intercom.5 said. Pointing at a voice channel says "Join voice", or "Connected" for the
  one you are in. Opening it any other way shows the lobby as before.
- **One call at a time.** Joining another voice channel leaves the one you were in, also when
  that was a call in a normal room. Calls started from a room or a direct message ring as
  before.
- **Nobody is rung when somebody drops in.** InterCom sends no call notification when it joins
  a voice channel and shows no incoming-call toast for one. Known limitation: other clients
  (Element, Element X) still send Matrix's call notification when they are the first to join.
- **Coming and going in the room list.** Somebody who joins a voice channel slides in, somebody
  who leaves stays for a moment, dimmed, before the row fades. With reduced motion nothing
  moves.
- Android (InterCom / Element X): a voice channel appears as an ordinary room with a call
  button; joining works the usual way, without the channel view, the list of people or the
  automatic leave. Read from the source, not tried on a device.

### Sounds

- **Join and leave sounds.** A soft rising chime when you join a voice channel or call and a
  falling one when you leave; the same pair, played by the call, when somebody else joins or
  leaves the call you are in. Changing channel plays the join chime only. Deafened, you hear
  your own and nobody else's. Several people arriving within a second and a half are one
  chime; calls with more than eight people make none for others.
- **Mute, unmute, deafen and undeafen each have their own cue**, in place of the two tones of
  1.12.35-intercom.6.
- **The sounds are InterCom's own**, worked out from sine waves by a script in the repository
  (`apps/desktop/intercom/gen-sounds.py` in the web fork, `scripts/intercom-sounds.py` in the
  call fork); none is taken from another product.
- **Custom sound pack.** Files named `join`, `leave`, `mute`, `unmute`, `deafen`, `undeafen`
  (`.ogg`, `.mp3`, `.wav`, 2 MB at most) in `~/.config/InterCom/sounds/` (Windows
  `%APPDATA%\InterCom\sounds\`) replace the built-in sounds after a restart. Nothing from that
  folder leaves the machine.
- Known limits: your own cues are played at a fixed volume on the default output, not on the
  call's output device or at its sound-effect volume; a call that is reloaded or popped out
  counts as leaving and joining. **Not listened to before release.**

### Updates

- **Updates when it starts.** A newer release is now installed before the window opens: a small
  window shows "Checking for updates…", "Downloading update · 42 %", "Installing…",
  "Starting…", and InterCom comes up as the new version with no click. Finding nothing costs a
  moment at most (GitHub gets two seconds, the start three in all); offline or on a stalled
  download InterCom starts as it is and offers the update in the app as before. Settings →
  InterCom → "Update automatically on launch" turns it off; it also needs "Check for updates
  automatically". With `--hidden` it happens without the window.
- A release that does not install at a start is not tried at a start again; it stays behind
  "Restart to update".
- Every start writes an `update_on_launch` record to the diagnostics log.
- **Not tried on a real install before release**: the unit tests cover the decisions and a swap
  in a temporary directory, not the small window, the Windows installer or a real restart. The
  first start after the release that follows this one is the test. 1.12.35-intercom.5 and .6
  take this release with their own updater ("Restart to update"). On Windows a hidden start
  that updates comes back with its window shown.

## 1.12.35-intercom.6

Uploads no longer fail when the sign-in token has run out, mute and deafen are one state that
holds with or without a call, the updater says what it is doing, and the account settings no
longer flash sections that do not belong there.

### Uploads

- **"Upload Failed" after a few minutes on a server that signs in through Matrix Authentication
  Service.** There the access token lives for some minutes and is renewed with a refresh token.
  Ordinary requests did that; a file upload was sent with whatever token there was, and with an
  expired one the server answered 401 `M_UNKNOWN_TOKEN`: the upload failed at once, until
  something else (sending a message) had renewed the token. An upload now renews the token
  itself: before it starts when the token has less than a minute left, and after a 401, followed
  by one more try. If the token cannot be renewed, the message says so instead of blaming the
  file. Each renewal is an `upload_token_refresh` record in the diagnostics log.

### Galleries

- **Pictures sent together that were shown one below the other: not reproduced, now logged.**
  A batch of four sent in an encrypted room during a call was reported as not grouped on
  intercom.5. The same case groups here in every variation tried against a made-up homeserver
  (encrypted, a call on in the room and joined, the chat beside the call, hidden events shown,
  the server's echo before and after the answer, with and without thumbnails), so the cause is
  not known. From this release the diagnostics log has a `gallery_decision` record for every run
  of pictures: for each picture whether it joined the one before, or why not, and what lay
  between them. It holds no text, names, URLs or IDs. If it happens again, that record says why.
- With the developer option "Show hidden events in timeline" on, what has a tile only because
  of that option (a call's membership events, reactions, edits) no longer parts two pictures.

### Mute and deafen

- **One state for the whole app**, as in Discord. The microphone and headphones buttons of the
  panel under the room list work at any time, also with no call on, and show how things stand:
  struck through in red when muted or deafened. The state is kept over restarts, and every call
  is joined with it: muted joins muted, deafened joins deafened (nothing is heard, shared screens
  included). A fresh install starts unmuted, so joining is as before.
- Deafening also mutes; undeafening puts the microphone back as it was before; unmuting while
  deafened ends the deafening.
- The buttons in the call, Ctrl+Shift+M and Ctrl+Shift+D, `--toggle-mute`, `--mute`, `--unmute`
  and `--toggle-deafen` on the command line and two new entries in the tray menu all change the
  same state. The cue sound is played once per change, for your own changes only.
- Ctrl+Shift+D deafens only while a call is on (without one it opens the space panel, as before),
  and on Windows the global shortcuts are still registered only during a call.
- **Not tried in a real call before release.** The state, its rules and the messages between the
  app and the call are covered by unit tests; that a call really joins muted before the
  microphone is published is for the first call to show. Every change is a `voice_state` record
  in the diagnostics log with where it came from.

### Updates

- **A check is quick, and says what it does.** "Check now" took 6 to 9 seconds in one report.
  Here the same request takes 0.03 to 0.4 s, so what was slow there is not known; the check now
  asks for five releases instead of thirty, sends the ETag of the last answer (GitHub then
  answers "not modified" without a body), gives up after 8 seconds with a message, and shows
  "Checking…" at once. How long each check took is an `update_check` record in the diagnostics
  log.
- **A bar over the user panel** while an update is on its way: a thin progress line and one line
  of text ("Downloading 1.12.35-intercom.7 · 42 % · 78 MB / 186 MB · 12 MB/s", "Verifying
  checksum…", "Unpacking…", "Ready" with a Restart button). A click on it shows the last ten
  steps with their times. It is gone when there is nothing to do; an error stays, with "Retry"
  and "Details".
- When an update is ready there is a dot on the settings button of the user panel, and "Restart
  to update" in the tray menu; either restarts into the new version. The toast is as before and
  can be dismissed without losing them.
- A check that the app made on its own and that failed (no network) is logged and no longer
  shown as an error.

### Settings

- **Account settings no longer show sections for a moment that are then taken away.** Whether
  the account is managed elsewhere (Matrix Authentication Service) is an answer of the server.
  Until it was there, the e-mail addresses, phone numbers, the password and "Deactivate account"
  were drawn, and removed a moment later. Now nothing of the account is drawn before the answer
  (a placeholder is), the addresses are not even asked for, and the answer is fetched when the
  app starts, so the tab normally opens complete. The sessions tab uses the same answer.

## Android 26.11.1-intercom.7

`android-v26.11.1-intercom.7`, based on Element X Android 26.11.1. Call library
0.1.2-intercom.5, RTC core 0.5.0-intercom.4. 26.11.1-intercom.6 was a test build and was not
released; what it brought is part of this release.

- **Native calls connect.** Every call on the native call screen ended about half a second
  after it opened, with the ringback just started and nothing said. Synapse advertises two
  transports in `matrix_rtc.transports`: first `m.livekit` with the SFU's `url` alone, then the
  legacy `livekit` one with the JWT service. The Rust SDK hands both over as `livekit`, so the
  call took the first, whose token can only come from the homeserver's MSC4195 `get_token`,
  which the SDK's bindings cannot ask for; the media connection was given up at once. A call
  now publishes on the advertised transport that has a JWT service (`/sfu/get`, as the WebView
  call and Element Call on the desktop do, so they see each other's media), and on one
  without only when there is no other.
- **A call that cannot connect says so instead of vanishing.** A call to one person whose own
  connection to the media server was given up ended as if you had hung up: the call screen
  closed without a word. It now ends as a lost connection with its reason, which the call
  screen shows.
- **Calls can be followed with adb in a release build.** Warnings and errors of the whole app,
  and everything about calls from debug up (the call library, the app's side of it, its
  Matrix backend and the RTC core's own records), are mirrored to logcat, with access tokens,
  JWTs and other secrets taken out: `adb logcat -s InterComCall matrix-rtc InterCom`. Nothing
  is mirrored twice when "Print logs to logcat" is on. The core's records also reach the app's
  log files now.
- **Developer options → Share logs** zips the app's log files and a dump of its logcat, with
  the same secrets taken out, and opens the share sheet. Nothing is uploaded by the app.
- Still to come: a call joins without a "dead man's switch" (MSC4140 delayed events are not in
  the SDK's bindings), so a phone that loses its connection mid-call stays listed in the call
  until its membership expires.

## Android 26.11.1-intercom.5

`android-v26.11.1-intercom.5`, based on Element X Android 26.11.1. Call library and RTC core as
in 26.11.1-intercom.4.

- **InterCom looks for an update every time it is opened**, at most once in half an hour, on
  any connection: the check is small. "Use mobile data" is now about downloads only.
- **"InterCom <version> is available" when you open the app**, with "Update now", "Later" and
  "Release notes". "Update now" downloads on whatever connection there is, mobile data
  included (the dialog says so when you are on it), shows the progress ("Cancel" there only
  closes the dialog; the update goes on), and hands the APK to
  Android's installer at once: without a question where Android allows that, otherwise with
  its confirmation. "Later" keeps the dialog away for 24 hours for that release; the dot in the
  settings stays. A newer release is offered at once.
- **Install updates automatically** (Settings → InterCom updates, on by default): a release
  is downloaded as soon as it is found, on Wi-Fi unless "Use mobile data" is on, and installed
  right away, with no dialog. It needs Android's permission for InterCom to install apps, so
  the first time the dialog asks for that instead; and on Android 12 or newer the system
  installs without a question, on older versions it asks for one tap, from a notification
  when InterCom is not on screen.
- An automatic update does not end a call: it waits until the call is over. One that you
  start yourself does not wait. An automatic installation that Android refused is not tried
  again by itself; the release is offered in the dialog instead.
- **The app does not come back by itself after an update.** Android closes an app to replace
  it and does not let it open a screen from the background afterwards, so a notification says
  "InterCom was updated", and a tap on it opens the app.
- 26.11.1-intercom.4 finds this release with its own updater: a notification when it next
  checks, or Settings → InterCom updates → Check now, then "Download and install".
- **Not tested on a device before release**, like the updater of 26.11.1-intercom.4, which
  this release is the first to exercise. Unit tests cover when opening the app checks, the
  snooze, the decision between installing and asking, and the wait for a call's end.

## Android 26.11.1-intercom.4

`android-v26.11.1-intercom.4`, based on Element X Android 26.11.1. The call library is
`0.1.2-intercom.3` and the RTC core `0.5.0-intercom.2`; neither changes how a call works.

- **InterCom updates itself.** Settings → InterCom updates: the app looks for a newer release
  when it starts and every twelve hours, on Wi-Fi unless "Use mobile data" is on, and tells you
  with a notification and a dot in the settings. "Update" in the notification, or "Download and
  install" in the settings, downloads the APK (about 125 MB) and installs it; "Check now" looks
  at once. Looking for updates can be switched off, and pre-releases can be asked for.
- What you will see the first time: Android asks you to allow InterCom to install apps
  ("Install unknown apps"), once, and may ask you to confirm the update. On Android 12 or
  newer, later updates install without a question. InterCom closes while it is replaced; a
  notification says when it is done, and a tap opens the app again.
- A download is installed only if it has the SHA-256 the release names and is signed with the
  same key as the app that is running; anything else is deleted, and the settings say why. When
  Android refuses an update, the screen says which of its reasons it gave (no space, blocked by
  a policy or Play Protect, conflict with the installed app, not for this device) and shows
  the system's own message below it.
- The check is a request to GitHub for the list of this repository's releases. Nothing about
  you or your account is in it; GitHub sees the phone's IP address, as with any download.
- **The APK is now also signed with the v1 and v3 schemes**, with the same key; before, with v2
  alone. One phone answered "App not installed" to 26.11.1-intercom.2, for a reason that is
  not known; signing with every scheme removes one possible cause, and the README has a new
  section "If the APK does not install" for finding the others.
- **No path of the build machine in InterCom's native library.** `libmatrix_rtc_ffi.so` of
  26.11.1-intercom.3 named the home directory it was built in, twice. The core's build now
  maps all of them away, gives the library a soname, and fails if `/home/` is still in it.
- Still arm64-v8a only. An APK for 32-bit phones would be another 125 MB per release and a
  second build of the core that nobody could try; it is not made.
- **Not tested on a device before release.** It builds, and unit tests cover the choice of the
  release, the version comparison, the checksum and certificate checks and the updater's
  states. The download, the installer's dialogue and the silent later update have not run on
  a phone: the first update, to the release after this one, is the test. Installing this
  version is by hand, once more; it installs over 26.11.1-intercom.3 and keeps the session.

## Android 26.11.1-intercom.3

`android-v26.11.1-intercom.3`, based on Element X Android 26.11.1. The call library is
`0.1.2-intercom.2`, and the RTC core under it is now InterCom's own build as well: the fork
[intercom-matrix-rust-rtc](https://github.com/c4g7-dev/intercom-matrix-rust-rtc) of
matrix-rust-rtc 0.5.0 (`0.5.0-intercom.1`), a new submodule.

- **Phone audio in a screen share at music quality.** What the phone plays is now sent as stereo
  Opus at 160 kbit/s, every frame of it; 128 and 192 kbit/s can be chosen under "Audio quality"
  in the share sheet. Before, it went out with the settings of a voice: 48 kbit/s in one
  channel, with silence left out, which cut quiet passages. The microphone is sent as before.
- **A shared screen's audio is played.** When somebody else shares a screen with audio, the phone
  now plays it, in stereo where it was sent so, with the voices and through the same output:
  earpiece, speaker or headset, with the call's volume keys.
- **A volume for every tile.** Press and hold somebody's tile: a slider from 0 to 200 % and
  "Mute for me", for that person's voice, and separately for the audio of the screen they share
  when you hold the share's tile. Only your phone hears the difference. It is remembered per
  person and per kind for later calls. The slider is the desktop's: half way is about half as
  loud, and 100 to 200 % is 0 to +12 dB, held back by a limiter where it would distort.
- arm64-v8a only, now by construction: the RTC core is built for that one ABI, and the build
  makes no other APK.
- What the self-built core changes for every call, compared with matrix-rust-rtc 0.5.0: nothing in
  what is sent unless a track asks for it (only the share's audio does); on the receiving side,
  a track that the media server offers as stereo is now answered and decoded as stereo, and a
  screen share's audio is handed to the app in two channels. The library exports the same
  symbols as 0.5.0 plus one record's metadata.
- Known limitations: a shared screen's audio is played as part of the call, so over a Bluetooth
  headset it is in the headset's call mode, mono and narrow. Stereo and the bitrate of the
  phone's audio depend on the media server (a LiveKit SFU) granting what the track asks for,
  which a current one does.
- **Not tested on a device or in a call before release.** It builds, and the unit tests cover
  what the encoder is asked for on both sides of the Rust boundary, the SDP change, the volume
  curve, the limiter and the screens' logic. Whether a call sounds as intended is for the first
  call to show. Android does not install an older version over a newer one: going back to
  `android-v26.11.1-intercom.2` means uninstalling this one first, which signs the app out.

## 1.12.35-intercom.5

Uploads no longer crawl over HTTP/3, InterCom updates itself, and the room list has voice
channels with the people in them and a panel for your call.

### Uploads

- **HTTP/3 is off by default.** Uploading several pictures failed with "Upload Failed" on a
  homeserver behind Traefik, which offers HTTP/3, in a GRE tunnel. Measured there: an upload over
  HTTP/3 (QUIC) ran at about 10 KB/s until it timed out; the same upload over HTTP/2 ran at 0.7 to
  3.7 MB/s. Chromium keeps using HTTP/3 once a server has offered it and does not fall back when it
  is slow, so InterCom now starts with `--disable-quic`. `--enable-quic` or
  `INTERCOM_ENABLE_QUIC=1` turns it back on. Nothing else changes: downloads, sync and calls
  (which are WebRTC, not HTTP) were not affected.
- An upload that fails without an answer from the server, or with a 5xx, 408 or 429, is tried once
  more after 1.5 s before "Upload Failed" is shown. What the server refused (too large, not
  allowed) and what you cancelled is not tried again.
- **Galleries: two cases in which pictures sent together were not grouped.** With the developer
  option "Show hidden events in timeline" on, no gallery was formed at all; that is fixed. And pictures whose uploads ended more than two minutes apart, as they did on the slow
  connection above, were shown one by one: pictures confirmed together in the batch dialog are
  now marked as one batch (`io.intercom.gallery` in the event, ignored by other clients) and
  grouped however long they took. Pictures sent before this release are grouped by time as
  before. In an encrypted room a batch was, and is, grouped while sending, once sent and after a
  restart; that is now covered by tests.

### Updates

- **InterCom updates itself** from the releases of this repository. It looks 30 seconds after it
  starts and every six hours, downloads the new version, checks it against the release's
  `SHA256SUMS` and then shows "InterCom <version> is available" with a "Restart to update" button
  and a link to the release notes. Nothing is installed before you click. Settings → InterCom has
  the switch for the automatic check, "Check now" and what the updater is doing.
- Linux: the downloaded archive is unpacked beside the install directory, and on restart the two
  are swapped; the previous version stays beside it as `<directory>.old`. InterCom then starts
  again with the options it was started with. The directory and the one above it must be writable;
  where they are not, the toast leads to the release page instead.
- If you start InterCom through a script of your own, let it export `INTERCOM_LAUNCHER` (its own
  path) so that the update starts the script again rather than the program behind it; see
  "Updates" in `element-web/apps/desktop/intercom/README`. `run-intercom.sh` does.
- Windows: the installer is downloaded and checked, and run silently on restart; it starts
  InterCom again.
- **1.12.35-intercom.4 and older do not know about updates**: install this version by hand once.
- The builds are not code signed. The checksum catches a broken download; it comes from the same
  release as the file, so it is no proof of who made it.
- `--no-update` turns the updater off. A build that is not a release never updates.

### Voice channels

- Rooms that are their call (video rooms and call rooms) are **voice channels**: they have a
  "Voice channels" section in the room list, after the "Text channels" (which used to be
  "Rooms"), and a speaker in place of the avatar. Favourites, People, low priority and your own
  sections are as they were, and a voice channel you move into one of those stays there.
- **Who is in the call is listed under the channel**, whether or not you are in it yourself. Once
  you are in it the list also shows who is talking (a ring around the avatar), whose microphone
  is off, who is sharing a screen ("LIVE") and whether you are deafened. Other people's
  deafening is not known to the call and not shown.
- **One click joins**: clicking a voice channel, or somebody in its list, opens it and joins
  without the lobby.
- **A panel under the room list**: your avatar, name and presence, and buttons for the
  microphone, deafen and the settings. While you are in a call, a strip above it says "Voice
  connected" (or "Reconnecting…") with the room, which is a button back to the call, and has the
  camera, screen share and leave buttons. They do what Ctrl+Shift+M, Ctrl+Shift+D and
  Ctrl+Shift+V do; starting a screen share shows the call first, where the screen is chosen. The
  bars beside "Voice connected" show connected or reconnecting, not a measured signal quality.
- The room list no longer folds away when you join a call.

### Look

- InterCom Dark has three layers: the space bar darkest, the room list between, the timeline
  lightest. Corners are 8 px. The search bar of the room list and the room header are 52 px
  high and line up. Messages of one sender sit closer together, and a new sender starts 12 px
  further down instead of 18. InterCom Light keeps its colours and gets the same layout.

### Diagnostics

- The `app_start` record says whether HTTP/3 was on (`quic`) and which InterCom release is running
  (`intercomVersion`).
- A failed upload writes an `upload_failed` record: the try, the HTTP status, the kind of error,
  the protocol the request went over (h2, h3, http/1.1) and whether it is tried again. Never a
  file name or a URL.
- The updater writes `updater` records for every step: the check, what was found, the download
  and its checksum, the swap or the installer, and errors.

### Builds

- Built like 1.12.35-intercom.4: on a Linux machine, the Windows installer cross-built with
  wine. It is not code signed.
- Not tested before release: an update from start to finish (there is no newer release to
  update to yet; the version comparison, the choice of release, the checksum and the directory
  swap are covered by tests with made-up releases and temporary directories), the Windows
  installer run by the updater, and everything above in a real call or against a real
  homeserver. The room list, the panel and both themes were looked at in the built web app with
  made-up data, with the call's messages to the app played by hand.

## 1.12.35-intercom.4

A call can share the room with its chat, pictures sent together are one gallery, and sending a
picture no longer waits on its preview.

### Calls

- **Call over the chat.** The call of a room is now shown above the room's timeline and
  composer, with a bar between them: drag it (or focus it and use the arrow keys, Home and End)
  to give the call more or less of the room. The height is remembered. The chevron on the bar
  folds the call away and brings it back (also: double click the bar, or Enter on it); the call
  goes on playing either way. The button beside it, and the one in the room header, give the
  call the whole room as before ("Call only"), and the header button brings the chat back. The
  choice is remembered; pop-out and picture-in-picture are as they were.
- **Click a tile to focus it.** One click on a tile shows it large with everybody in a strip
  beside it; a click on it again, or Escape, returns to the layout that was chosen. Other
  screen shares stay a page away in the large tile. A double click is still fullscreen, which
  is why a single click takes a fifth of a second to act.
- Diagnostics overlay: a screen share whose sound you muted for yourself (or turned to 0 %, or
  while deafened) now reads "receiving … · muted by you" in grey instead of a red "no sound".
  A browser measures no level for audio it does not play, so the check judges such a share by
  what arrives. `tools/diag-summary.py` leaves those readings out as well.

### Messages

- **Galleries.** Pictures sent one after the other by the same person, within two minutes of
  each other and with nothing between them, are shown as one grid of cropped previews, three
  to a row, with "+N" on the last one when there are more than nine. A click opens the picture;
  the lightbox then has previous and next buttons (and the arrow keys) for the whole gallery,
  and shows "2 of 5". Every picture is still an ordinary image message, so other clients show
  them as before, and reactions, replies and the menu of a single picture are reached from the
  lightbox. A picture you are linked to keeps a tile of its own.
- **Several pictures are sent as one batch.** Choosing, dropping or pasting more than one
  picture asks once, shows them as the gallery they will be, and takes an optional caption,
  which is sent with the first.
- **Sending a picture is faster.** What happened before the upload of a 12 megapixel JPEG,
  measured in the app's browser engine: about 100 ms to decode it, 475 ms to compute its
  blurhash from the 800 × 600 thumbnail, then the thumbnail's upload, and only then the
  picture's own. Now the picture's upload starts at once and the thumbnail is made beside it;
  the blurhash is computed from a 64 pixel copy (3 ms); the picture is decoded off the main
  thread; a PNG is no longer read whole and checksummed to find out whether it is a hi-dpi
  screenshot; and a JPEG is no longer read to find out whether it is animated. A video or
  audio file is no longer turned into a base64 copy in memory to read its length and first
  frame. The events are what they were: `m.image` with `info`, thumbnail and blurhash.
- A file that needs none of this (a .zip) was and is sent as it is. On a homeserver that makes
  its thumbnails while it answers the upload (Synapse, for unencrypted pictures) that part of
  the wait is the server's and stays.

### Diagnostics

- Every upload writes `upload_phase` records to the diagnostics log: how long decoding, the
  thumbnail, the blurhash, reading, encrypting, each request and the event took, with the
  file's size and type (never its name), and a closing record with the total.
  `tools/diag-summary.py` lists them under "Uploads".

### Builds

- The web app no longer contains the paths of the machine it was built on.
- Built like 1.12.35-intercom.3: on a Linux machine, the Windows installer cross-built with
  wine. It is not code signed.
- Not tested in a real call or against a real homeserver before release: the gallery, the
  lightbox, the batch dialog and the call over the chat were looked at in the built app with
  made-up data; focusing a tile and the overlay change are covered by unit tests only.

## 1.12.35-intercom.3

The volume above 100 % is now clearly louder, and the diagnostics overlay judges share audio
per member.

### Calls

- **Volume above 100 % that is heard.** 200 % used to be twice the amplitude (+6 dB) with
  nothing to stop the peaks from clipping, which was barely louder. The second half of the
  slider is now 0 to +12 dB in even steps (150 % is +6 dB, 200 % is +12 dB, four times the
  amplitude), played through a limiter so that loud passages are held back instead of
  distorting. The same for a member's voice and for a screen share's audio, in the tile, in
  the menus, in fullscreen and in the pop-out window.
- The sliders show the gain beside the percentage above 100 %, e.g. "180% · +9.6 dB".
- Below 100 % the slider is in steps the ear takes as even as well: half way is about half as
  loud (−12 dB) rather than −6 dB. **A volume set below 100 % before this release is therefore
  quieter than it was**; move the slider up a little where that matters.
- Dragging the slider no longer rebuilds the audio path for every step, and boosted audio
  follows the output device chosen in the call when it changes.

### Diagnostics

- A volume change is written to the diagnostics log with its gain in dB and whether the limiter
  is in the path.
- Overlay: "Share audio flowing" is now "My share audio sending" (the own share's bitrate and
  level) and "Share audio received from <name>" for each member who is sharing a screen with
  audio. A member who is not sharing no longer turns it red while your own share is fine.
  "Receiving top layer" is per member too and is not shown where nobody shares. In the log the
  checks are `share_audio_send`, `share_audio_recv:<member>` and `top_layer:<member>`;
  `tools/diag-summary.py` reads both the new and the old form.

### Builds

- Built like 1.12.35-intercom.2: on a Linux machine, the Windows installer cross-built with
  wine. It is not code signed.

## Android 26.11.1-intercom.2

`android-v26.11.1-intercom.2`, based on Element X Android 26.11.1. The call library is now
InterCom's own fork of element-call-android 0.1.2 (`0.1.2-intercom.1`), a new submodule.

- **Phone audio in a screen share.** The sheet that now opens when you tap the share button has
  a "Share phone audio" switch, on by default: viewers hear what the phone plays (music, videos,
  games) as the share's own audio, with its own volume slider on the desktop. Android 10 or
  newer. Apps that forbid being recorded, and phone calls, are silent in it by Android's design.
- **Sharper screen share.** The screen is sent at its own resolution, up to 1440p on the long
  edge, at 30 fps, as a single layer of up to 10 Mbit/s (about 8 for a 1080 × 2400 screen)
  instead of 1280 px at 15 fps with simulcast. 1080p, 720p and 15 fps can be chosen in the same
  sheet; the choice is remembered. VP8 unless another codec is chosen in the developer options.
- **Equal grid layout.** Call settings → Preferences → Layout → Equal grid: every tile the same
  size, cameras, avatars and shared screens alike, shares uncropped, nothing in the spotlight,
  as large as the screen allows upright or sideways. Remembered. Double tap still fills the
  screen with one tile.
- The version name carries the InterCom revision and the version code grows with it.
- Known limitations: the phone audio is sent with the RTC core's default audio settings (Opus at
  up to 48 kbit/s, with silence suppression; stereo is not negotiated), not yet at music
  bitrate, which needs a change in the Rust core; a share received on the phone has no sound;
  no volume control per tile; a 1440p or 1080p share at 30 fps is demanding for a phone;
  arm64 only; not tested on a device before release.

## Android 26.11.1-intercom.1

First release of InterCom for Android (`android-v26.11.1-intercom.1`), based on Element X
Android 26.11.1 and element-call-android 0.1.2. Android versions are
`<Element X Android version>-intercom.<n>`.

- Own name, icon and application id (`com.c4g7.intercom.android`); installs next to Element X.
- Native MatrixRTC calls by default instead of the Element Call web view, with screen sharing
  (1280 px long edge, 15 fps: the preset of element-call-android, which has no option for it).
- OAuth client registration that Matrix Authentication Service accepts for the app's own
  redirect scheme.
- Push notifications through UnifiedPush only (no Firebase); a distributor app such as ntfy is
  required.
- No analytics, no bug report upload.
- Known limitations: the phone's audio is not part of a screen share; arm64 only; no automatic
  updates; not tested on a device before release.

## 1.12.35-intercom.2

A maintenance release: one visual fix and new release tooling. Calls, audio and layout are the
same as in 1.12.35-intercom.1.

### Fixes

- Sign-in page: the side panel with the logo was a flat grey in the InterCom Dark theme. The
  sign-in card is now one flat surface in the theme's colours, with a hairline border.

### Builds

- New: a GitHub Actions workflow that builds a release from the tagged source, the Linux archive
  on Linux and the Windows installer on Windows, and publishes it. The files of this release
  were still built like those of the first one: on a Linux machine, the Windows installer
  cross-built with wine. It is not code signed.
- The two source forks say at the top of their README that they are the InterCom forks.

### Unchanged since 1.12.35-intercom.1

For reference, the call features of the first release, all in this build as well:

- Volume above 100 % per participant and per screen share, with the fixes for it: the volume no
  longer jumps when a tile comes back below 100 %, and deafen silences boosted tiles too.
- Equal grid layout: every tile the same size, screen shares included.
- Linux: the share dialog lists the audio outputs (sinks) and the applications playing into
  them; several sources are mixed into the share and can be changed while sharing.
- Shortcuts in a call (Ctrl+Shift+M, Ctrl+Shift+D, Ctrl+Shift+V) and the same actions from the
  command line (`--toggle-mute`, `--toggle-deafen`, `--toggle-camera`, `--leave-call`); global
  on Windows while a call is on.

## 1.12.35-intercom.1

First public release. Based on Element Web / Desktop 1.12.35 and Element Call 0.29.0-rc.2.

### Calls and screen share

- Screen share at native resolution ("Auto": native, capped at 1440p; "Native": no cap), with
  presets for text (sharp, 30 fps, resolution never given up), motion (60 fps) and low bandwidth.
- Higher screen share bitrates (about 10 Mbps at 1080p, 15 Mbps at 1440p), kept within a
  configurable server egress budget that is shared between the viewers.
- Codec choice for screen share (Auto, VP9, AV1 where every viewer can decode it), custom bitrate
  and frame rate under "Advanced".
- The content hint asked for is kept for every codec, and video keeps flowing while the window is
  in the background.
- Fix: the microphone is no longer muted right after joining a call.
- Shortcuts in a call: Ctrl+Shift+M mutes, Ctrl+Shift+D deafens, Ctrl+Shift+V toggles the camera.
  The same actions from the command line (`intercom --toggle-mute`, `--toggle-deafen`,
  `--toggle-camera`, `--leave-call`) for a compositor's key bindings; global on Windows while a
  call is on.

### Audio

- Screen share audio, in stereo and without voice processing.
- Linux: share what plays into any PipeWire / PulseAudio output. The share dialog lists the
  outputs and the applications playing into each; several sources can be mixed and adjusted
  while sharing.
- Windows: system audio with the screen share, without the call's own sound.
- Volume per participant and per screen share, 0 to 200 %, remembered; "Mute for me".
- Calls never change the system's microphone volume.

### Layout and windows

- Fullscreen for every tile.
- Pop-out: any tile in its own window.
- Equal grid layout: every tile the same size, screen shares included.

### App

- Own name, icon, profile directory (`~/.config/InterCom`) and URL scheme; installs next to
  Element without sharing data with it.
- Flat dark and light themes.
- Hardware video decoding on Linux (VA-API) enabled by default.
- Call diagnostics: an overlay with live statistics for every track (Ctrl+Alt+D), a JSON-lines
  log per run, and `tools/diag-summary.py` to turn logs into verdicts.
- Windows x64 installer, cross-built from Linux (not code signed).

### Known limitations

- No hardware video encoding on Linux with NVIDIA GPUs (Chromium has no NVENC backend there).
- No macOS build.
- No automatic updates.
