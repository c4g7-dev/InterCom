# Building Lattice

Lattice for the desktop is built from two forks, checked out as submodules of this repository
(the three of Lattice for Android are under [Android](#android)):

| Directory      | Fork of                                                       | Branch     |
| -------------- | ------------------------------------------------------------- | ---------- |
| `element-web`  | [element-hq/element-web](https://github.com/element-hq/element-web) (web + desktop) | `intercom` |
| `element-call` | [element-hq/element-call](https://github.com/element-hq/element-call)               | `intercom` |

The web app bundles the Element Call build from the sibling `element-call` directory, so the two
must sit next to each other, as they do in this repository.

## Requirements

- Linux x64 (the Windows installer can be cross-built from Linux; releases build it on Windows)
- Node.js 22.18 or newer, and pnpm 12 (`corepack enable` picks the version each fork pins)
- A C/C++ toolchain and Python 3, in case a native module of Element Desktop has no prebuilt
- About 8 GB of free memory for the web build; a few GB of disk for dependencies
- For the Windows installer only: `wine`

## Get the source

```sh
git clone --recurse-submodules https://github.com/c4g7-dev/Lattice.git
cd Lattice
```

The upstream repositories are large. `git clone --recurse-submodules --filter=blob:none` keeps the
download small.

## Linux

```sh
# 1. Element Call, as the package the web app embeds
(cd element-call && pnpm install --frozen-lockfile && scripts/build-intercom-embedded.sh)

# 2. Web app and desktop app
(cd element-web && pnpm install --frozen-lockfile)
element-web/apps/desktop/intercom/build.sh
```

The result is `element-web/apps/desktop/dist/linux-unpacked/` and a `tar.gz` beside it. Start it
with `./run-intercom.sh`.

Options, as environment variables of `build.sh`:

| Variable            | Effect                                                                    |
| ------------------- | ------------------------------------------------------------------------- |
| `INTERCOM_DIST_DIR` | Output directory, e.g. `dist-next` to build beside a running copy         |
| `INTERCOM_TARGET`   | `win` to build the Windows installer                                      |
| `WEBPACK_JOBS`      | Caps the minifier's worker processes when memory is tight                 |
| `NODE_OPTIONS`      | Defaults to `--max-old-space-size=6144`                                   |

`build.sh --skip-web` reuses the web app that is already built in `element-web/apps/web/webapp`.

## Windows installer (from Linux)

```sh
env -u DISPLAY -u WAYLAND_DISPLAY \
    WINEPREFIX="$HOME/.cache/electron-builder/intercom-wine-prefix" \
    INTERCOM_TARGET=win \
    element-web/apps/desktop/intercom/build.sh --skip-web
```

This writes `element-web/apps/desktop/dist-win/Lattice-Setup-x64.exe` (NSIS, per user, x64).
Two names in the build are kept from before the rename on purpose, for the transition
(`element-web/apps/desktop/intercom/build.json`, `electron-builder.ts`): `productName` in the
packaged `package.json` stays `InterCom`, since the profile directory and the Linux keyring entry
are named after it, with the name people see beside it as `brand` / `intercomBrand`; and the
program file stays `InterCom.exe` (`intercom` on Linux) in the same install directory, so that
shortcuts, pins and the autostart entry go on working. What the installer does about the
shortcuts of an older install is in `element-web/apps/desktop/intercom/installer.nsh`.
Unsetting `DISPLAY` and `WAYLAND_DISPLAY` keeps wine off the desktop, and the separate
`WINEPREFIX` keeps it out of `~/.wine`.

- The installer is not code signed.
- Search in encrypted rooms needs the Windows prebuilt of the search index, which pnpm leaves out
  on Linux unless asked:
  `pnpm install --frozen-lockfile --os linux --os win32 --cpu x64 --filter element-desktop`.

## Android

Lattice for Android is built from three submodules, each into the next: `matrix-rust-rtc` (the
RTC core, a fork of element-hq/matrix-rust-rtc, in Rust), `element-call-android` (the native call
library, a fork of element-hq/element-call-android) and `element-x-android` (the app, a fork of
Element X Android). Neither fork of the first two is on Maven Central, so each is first published
to the local Maven repository (`~/.m2/repository`), where the next build looks for exactly the
version it names: `matrix_rtc` in `element-call-android/gradle/libs.versions.toml` for the core,
`element_call` in `element-x-android/gradle/libs.versions.toml` for the library.

Requirements:

- JDK 21 (17 is enough for the core), the Android SDK (platforms 34 and 37, build tools 37.0.0)
  with `ANDROID_HOME` set.
- For the core: the Android NDK (`ANDROID_NDK_HOME`, or any version under `$ANDROID_HOME/ndk`), a
  C++ toolchain, [rustup](https://rustup.rs/) with the stable toolchain and the
  `aarch64-linux-android` target, and `cargo-ndk` (`cargo install cargo-ndk`). A distribution's
  own Rust package has no Android target; rustup can be kept apart from it by setting
  `RUSTUP_HOME` and `CARGO_HOME` to directories of their own and putting `$CARGO_HOME/bin` first
  in `PATH` for these commands only. The first build downloads a prebuilt libwebrtc.

```sh
git submodule update --init matrix-rust-rtc element-call-android element-x-android

# 1. The RTC core, into ~/.m2 as io.element.android:matrix-rtc-android:0.5.0-intercom.<n>
(cd matrix-rust-rtc && scripts/build-intercom-android.sh)

# 2. The call library, into ~/.m2 as io.element.android:element-call-*:<version>-intercom.<n>
(cd element-call-android && ./gradlew publishToMavenLocal)

# 3. The app
(cd element-x-android && ./gradlew :app:assembleFdroidRelease)
```

The APK is written to `element-x-android/app/build/outputs/apk/fdroid/release/`. There is one,
for arm64-v8a: the core is built for that ABI only, and an APK for another would have no call
library to load. It is signed with the key given by `INTERCOM_ANDROID_STOREFILE`,
`INTERCOM_ANDROID_STOREPASSWORD`, `INTERCOM_ANDROID_KEYALIAS` and `INTERCOM_ANDROID_KEYPASSWORD`
(schemes v1, v2 and v3), or with the debug key when these are not set; an APK signed with
another key does not install over a released one, and the app's updater refuses it.

The core: `scripts/build-intercom-android.sh` builds the `matrix-rtc-ffi` crate with its `media`
feature in the `mobile-release` profile (about five minutes and 3 GB of disk the first time),
generates the Kotlin bindings from the built library, checks that libwebrtc's JNI symbols are
exported, and packages the AAR. Paths of the build machine are mapped away in the library
(`--remap-path-prefix` for Rust, `-ffile-prefix-map` for the C++ that crates compile, and a
soname for the linker), and the script fails if `/home/` is still in it. The other native
libraries of the APK are other projects' builds and name their own build machines. The
`livekit` crate is a patched copy inside the fork (`vendor/`), so nothing but crates.io and the
libwebrtc download is needed. What the fork changes is in its README.

Checks: in `matrix-rust-rtc`, `cargo test -p matrix-rtc-transport -p matrix-rtc-livekit --lib`
and `cargo test -p matrix-rtc-ffi --features media --lib` (they run on the build machine, and
compile libwebrtc for it); `./gradlew test runQualityChecks` in `element-call-android`; and
`./gradlew :features:callnative:impl:testDebugUnitTest :features:intercomupdate:impl:testDebugUnitTest`
in `element-x-android`.

Versions: the app is `<Element X version>-intercom.<n>` (`INTERCOM_REVISION` in
`element-x-android/plugins/src/main/kotlin/Versions.kt`), with the `<n>` of the desktop release
of the same round, 1 to 79. The version code is
`((2000 + yy) * 10000 + mm * 100 + r) * 100 + 20 + n` for Element X `yy.mm.r`: 20 is the ABI
digit of arm64-v8a, the one APK there is, and `<n>` is added to it, so 2026110127 for
26.11.1-intercom.7 and 2026110135 for 26.11.1-intercom.15. A revision of two digits runs into
the ABI's digit; the codes keep rising with `<n>` up to 79, where the next Element X version's
begin; the library is `<upstream version>-intercom.<n>` (`VERSION_NAME` in
`element-call-android/gradle.properties`); the core is `<upstream version>-intercom.<n>`
(`INTERCOM_VERSION` in `matrix-rust-rtc/scripts/build-intercom-android.sh`). When the core's
version changes, change `matrix_rtc` in the library's catalog with it, and when the library's
changes, `element_call` in the app's.

### Releasing

```sh
# CHANGELOG.md has a "## Android <app version>" section, the three forks are committed,
# the APK is built with the release key
tools/android-release.sh 26.11.1-intercom.15
```

It checks the APK (package, version name and code, the certificate of every release so far,
signature schemes v2 and v3, arm64-v8a alone, no path of the build machine in the core), tags
the three forks `intercom-android-v<app version>` and this repository `android-v<app version>`,
pushes, and publishes the GitHub release "[Android] Lattice <app version> · arm64" with the APK
under two names, `Lattice-Android-<app version>-arm64-v8a.apk` and
`InterCom-Android-<app version>-arm64-v8a.apk`, with `android-update.json` and `SHA256SUMS`.
The release is a draft until its files are on it, and is never marked "latest": that is the
desktop's. `--no-publish` stops after collecting the
files in `release/android-<app version>/`; `--prerelease` publishes a pre-release, which the
app offers only where "Offer pre-releases" is on. `tools/android-release.sh --help` has the rest.

The app updates itself from these releases (`element-x-android/features/intercomupdate`). It
lists the repository's releases, keeps the tags `android-v<app version>` (the desktop's are
`v<version>`), leaves out drafts and, unless asked, pre-releases, and reads `android-update.json`
of the newest one that is newer than itself:

```json
{
  "schema": 1,
  "package": "com.c4g7.intercom.android",
  "versionCode": 2026110124,
  "versionName": "26.11.1-intercom.4",
  "abi": "arm64-v8a",
  "minSdk": 24,
  "apk": "InterCom-Android-26.11.1-intercom.4-arm64-v8a.apk",
  "size": 130000000,
  "sha256": "<SHA-256 of the APK>",
  "notes": "<plain text, shown in the app>"
}
```

`versionCode` is what the app compares with its own; the script reads it from the APK. The
version code derived from the tag (see *Versions* above) only orders the list, and stands in for a release without
the file, whose checksum the app then takes from `SHA256SUMS`. The app installs an APK only
if it has that SHA-256 and the signing certificate of the running app, so **every release must
be signed with the same key**; the script refuses an APK that is not. A release the app should
not offer yet stays a draft or a pre-release.

The APK has two names since the app is called Lattice (26.11.1-intercom.15). 26.11.1-intercom.14
and older take a release only if it has `InterCom-Android-<app version>-arm64-v8a.apk`, if
`apk` in `android-update.json` is that name, and if the files' addresses begin with
`https://github.com/c4g7-dev/InterCom/releases/download/`; so the file keeps being published
under the old name and the manifest keeps naming it (the script checks that). Since the rename of
this repository to `c4g7-dev/Lattice` those versions find no update any more; later versions
take the file `apk` names, under either name, from either name of the repository
(`ReleaseSelector.DOWNLOAD_PREFIXES` and `apkNames`).

26.11.1-intercom.7 and older read a revision of one digit only: they do not see a tag such as
`android-v26.11.1-intercom.14`. `tools/android-release.sh 26.11.1-intercom.14 --bridge
26.11.1-intercom.9` also publishes the same APK as the release `android-v26.11.1-intercom.9`,
whose `android-update.json` names the bridge's version and file and the version code of the
real APK, which is what those versions compare and check. They install it and are then
26.11.1-intercom.14. Newer versions order the bridge below the real release and ignore it. It
is published once per Element X version at most, and 9 is the last tag the old versions read.

## Configuration

The bundled configuration is `element-web/apps/desktop/intercom/config.json` (brand, themes,
default homeserver). A `config.json` in the profile directory (`~/.config/InterCom/` on Linux,
`%APPDATA%\InterCom\` on Windows) overrides it without a rebuild.

The screen share egress budget is in `element-web/apps/web/res/intercom/element-call-config.json`.

## Releases

Releases can be built by GitHub Actions ([release.yml](../.github/workflows/release.yml)): the
Linux archive on a Linux runner, the Windows installer on a Windows runner (no wine), from the
submodule commits the tag pins. This needs GitHub Actions to be usable for the repository's account.

```sh
# CHANGELOG.md has a "## <version>" section, the forks' intercom branches are committed
tools/release.sh 1.12.35-intercom.2 --ci
```

That commits the submodule pointers, tags the three repositories and pushes. The workflow then
publishes the GitHub release with the notes from `CHANGELOG.md`, `Lattice-<version>-linux-x64.tar.gz`,
`Lattice-Setup-<version>-x64.exe`, both again under the names from before the rename
(`InterCom-…`, for the installs that look for those) and a `SHA256SUMS` over every file of the release; files
that were added to the release by other means are kept. To build a tag again:
`gh workflow run release.yml --ref v<version> -f version=<version>`.

Without `--ci`, `tools/release.sh <version>` builds both targets on this machine (the Windows
installer with wine) and publishes them itself; the releases so far were made this way. Run `tools/release.sh --help` for the options.

## Keeping up with upstream

Each fork's `intercom` branch sits on an upstream release tag (`git describe --tags` shows which).
To move to a newer release, rebase the branch onto the new tag in each fork, build, and commit the
new submodule pointers here.
