<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/profile/hero-static.png">
  <img src="assets/profile/hero.gif" width="100%" alt="A dark CRT monitor glowing pale grey-white, showing the name SAKSHAAM in warped serif capitals above the line: software that shows its working.">
</picture>

<p align="center">
  <b>Sakshaam Kaushal</b>
</p>

<p align="center">
  <a href="#-whoami">whoami</a> ·
  <a href="#projects">projects</a> ·
  <a href="#-cat-arsenaljson">arsenal</a> ·
  <a href="#-git-log---oneline">log</a> ·
  <a href="#-ping-sakshaam">ping</a>
</p>

## `$ whoami`

Most of what I build has the same itch behind it: a system should be able to say why it did what it did. That's why PERPLEXED checks every answer in code before anyone reads it, why every sentence in Mirror carries a label, and why classic2gz lists each behaviour it couldn't carry over instead of quietly dropping it.

The rest of the time I make things that are simply nice to have running: a squirrel on the taskbar, a shooter on a tiny TFT screen.

```text
now        classic2gz 0.1.0 is out · next on its roadmap: ros2_control and world-file systems
recently   PERPLEXED 2.0 backend, built against a hard deadline
```

## `~/projects`

<table><tr><td nowrap>
<a href="#win-perplexed"><img src="assets/profile/folders/perplexed.png" width="158" alt="perplexed folder"></a>
<a href="#win-mirror"><img src="assets/profile/folders/mirror.png" width="158" alt="mirror folder"></a>
<a href="#win-classic2gz"><img src="assets/profile/folders/classic2gz.png" width="158" alt="classic2gz folder"></a>
<a href="#win-apricot"><img src="assets/profile/folders/apricot.png" width="158" alt="apricot folder"></a>
<a href="#win-galaga"><img src="assets/profile/folders/galaga.png" width="158" alt="galaga folder"></a>
</td></tr></table>

<table>
<tr><td>
<details>
<summary><a name="win-perplexed"><img src="assets/profile/windows/perplexed.png" width="93%" alt="perplexed.exe: click to open"></a></summary>

### PERPLEXED 2.0

**An AI consulting competition where the company you investigate is simulated, and its employees are AI agents.**

Teams can't open the company's records. Everything they learn comes from interviewing its staff, and what each person will reveal depends on the company, how far they trust the team, and the phase of the event.

- **Disclosure is decided in code, not by the model.** Deterministic eligibility rules pick which passages a stakeholder may reveal, and how: quote, paraphrase, aware, or deny.
- **The model cites; the database quotes.** Every reply is checked for leaks, figures in paraphrase mode and ungrounded facts before anyone sees it. Evidence cards are rendered from the case text, never from the model's wording.
- **No vector database, on purpose.** Retrieval is rules plus full-text ranking, which keeps every disclosure auditable. A hostile-question red-team suite runs against it.

`Python` `FastAPI` `PostgreSQL` `SQLAlchemy` `Alembic` `WebSockets` `Claude API` `Preact`

**Status** &nbsp;ran at the November 2026 event, built with two collaborators &nbsp;·&nbsp; [repository](https://github.com/banana-peels-nonano/perplexed_backend)

</details>
</td></tr>
</table>

<table>
<tr><td>
<details>
<summary><a name="win-mirror"><img src="assets/profile/windows/mirror.png" width="93%" alt="mirror.exe: click to open"></a></summary>

### Mirror

**Reads a household's own bank data, with consent, and checks it against the public rules that decide what happens next.**

A household's costly moments often leave a single trace in its bank data: a charge for a returned premium, a collection that stopped. The rules that follow, such as an insurer's grace period, RBI's overdue rule or where a subsidy is routed, are public, but the household rarely sees the two side by side.

- **Consent first.** A live consent through the Account Aggregator sandbox, a single-use fetch, decrypted on the machine running Mirror.
- **Every sentence is labelled** as observed, rule, our reading, or only-you-can-tell-us. Live, recorded, replayed and simulated data are labelled on screen as well.
- **Read-only by design.** It never moves money and never recommends a product.

`Python` `Flask` `Account Aggregator` `Anumati sandbox`

**Status** &nbsp;built for the CDPG Stage II finals at IIM Bangalore, 30 September 2026 &nbsp;·&nbsp; [repository](https://github.com/banana-peels-nonano/IIMB_DPI)

</details>
</td></tr>
</table>

<table>
<tr><td>
<details>
<summary><a name="win-classic2gz"><img src="assets/profile/windows/classic2gz.png" width="93%" alt="classic2gz: click to open"></a></summary>

### classic2gz

**Scans and migrates ROS 2 simulation packages from Gazebo Classic to the new Gazebo.**

Moving a robot off Gazebo Classic means rewriting its simulator plugins by hand and hoping the topics, frames and defaults still behave the same afterwards. `scan` finds every Classic dependency; `migrate` rewrites the common plugins and says exactly what changed.

- **Only the plugin changes.** Files are edited as text, not re-serialised, and every character outside the rewritten elements is checked to be byte-identical on every run.
- **Behaviour over spelling.** Mappings were written from the plugins' source code, differing defaults are written out, topic names are resolved the way ROS resolved them, and a matching `ros_gz_bridge` config is generated.
- **Tested against the real thing.** CI runs the test worlds in Gazebo Classic and, migrated, in Gazebo Harmonic: 47 of 58 measured values match, and the 11 that differ are exactly the ones the report announces. On nine public ROS 2 repositories it rewrote 37 plugins across 15 files and refused none.

`Python` `ROS 2` `Gazebo` `ros_gz_bridge` `pytest` `GitHub Actions`

**Status** &nbsp;0.1.0 alpha, on [PyPI](https://pypi.org/project/classic2gz/) &nbsp;·&nbsp; [repository](https://github.com/banana-peels-nonano/classic2gz)

</details>
</td></tr>
</table>

<table>
<tr><td>
<details>
<summary><a name="win-apricot"><img src="assets/profile/windows/apricot.png" width="93%" alt="apricot.exe: click to open"></a></summary>

### Apricot

**A tiny squirrel that lives on your Windows taskbar.**

A hidden window's taskbar button *is* the squirrel. It animates there frame by frame, wandering between idling, walking, sitting, sleeping and nibbling, and its right-click Jump List lets you feed it a nut.

- A data-driven pet engine: behaviour lives in a JSON pet pack, so changing the file changes the squirrel's personality without recompiling.
- Ships as one self-contained `.exe`, built and released by GitHub Actions.

`C#` `.NET 8` `WPF` `GitHub Actions` &nbsp; <sub>squirrel art by [Elthen](https://elthen.itch.io/2d-pixel-art-squirrel-sprites), CC BY-NC 4.0</sub>

**Status** &nbsp;released for Windows 10 and 11 &nbsp;·&nbsp; [download](https://github.com/banana-peels-nonano/Apricot/releases) &nbsp;·&nbsp; [repository](https://github.com/banana-peels-nonano/Apricot)

</details>
</td></tr>
</table>

<table>
<tr><td>
<details>
<summary><a name="win-galaga"><img src="assets/profile/windows/galaga.png" width="93%" alt="galaga.hex: click to open"></a></summary>

### Galaga

**A vertical shooter for an Arduino Nano and an ILI9341 TFT.**

A three-layer parallax starfield, particle explosions, three-button controls, and a high score that survives power-off in EEPROM, all inside an ATmega328.

`C++` `Arduino` `PlatformIO` `ATmega328`

**Status** &nbsp;first build, May 2026 &nbsp;·&nbsp; [repository](https://github.com/banana-peels-nonano/Galaga)

</details>
</td></tr>
</table>

<img src="assets/profile/divider.png" width="100%" alt="">

## `$ ls ~/experiments`

**[Charter House](https://github.com/banana-peels-nonano/atrium)** · a governed, model-agnostic system for pressure-testing a startup idea before anyone builds it. A hash-chained, append-only ledger; personal data that provably never leaves for a cloud model; single-use approval tokens for anything irreversible; 787 tests behind ten CI merge gates. Finished to its v1 boundary, then pointed at its own premise and archived on purpose. The retrospective in its README is the most useful part.

## `$ cat arsenal.json`

```json
{
  "languages": ["Python", "C#", "C++", "TypeScript", "JavaScript", "SQL"],
  "backend":   ["FastAPI", "Flask", "SQLAlchemy", "Alembic", "PostgreSQL", "WebSockets"],
  "robotics":  ["ROS 2", "Gazebo Classic", "Gazebo Harmonic"],
  "ai":        ["Claude API", "Groq", "Ollama", "LanceDB"],
  "desktop":   [".NET 8", "WPF"],
  "embedded":  ["Arduino", "PlatformIO"],
  "tooling":   ["pytest", "Ruff", "uv", "Docker", "GitHub Actions"]
}
```

## `$ git log --oneline`

<!-- gitlog:start -->
```text
39117a9  2026-12-04  classic2gz         test: compare odometry consistency, not totals that dep…
b89413e  2026-11-22  perplexed          Records tab: option to show every company's records to…
68c936a  2026-09-29  mirror             final demo build and operator runbook
7db126a  2026-08-02  charter-house      feat(core-loop): the founder's words reach the model +…
f6189b1  2026-06-24  apricot            refactor: drop dead procedural RenderConfig, fix stale…
607a0f5  2026-06-13  the_charter_house  Seed LESSONS.md with 30 lessons extracted from the idea…
5c00112  2026-05-29  galaga             Initial Galaga project
```
<!-- gitlog:end -->

<img src="assets/profile/divider.png" width="100%" alt="">

## `$ ping sakshaam`

[LinkedIn](https://www.linkedin.com/in/sakshaam-kaushal) &nbsp;·&nbsp; [GitHub](https://github.com/banana-peels-nonano)

<details>
<summary><code>$ cat .plan</code></summary>

```text
Login: sakshaam                          Name: Sakshaam Kaushal
Plan:
  - teach classic2gz ros2_control, then world files
  - keep the squirrel fed
  - [redacted]
  - [redacted]
No unread mail.
```

</details>

<p align="center"><sub>signal stable · last updated December 2026</sub></p>
