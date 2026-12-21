I'm continuing a project from a Claude Code cloud session. You're now running locally on my Mac (M2 MacBook Air, 8 GB RAM, 256 GB disk).

## Repo
`masonmoomoomilk/videos`, branch `claude/adoring-carson-dmr757`. It's the Super-Motion-Kit: a code-made vertical short-film kit.
- Read `CLAUDE.md`, `PLAYBOOK.md`, `docs/TASTE.md` and `docs/HOOKS-AND-STORY.md` first.
- Then read `docs/trend-notes/2026-12-20-in-this-town.md`. It's my study of the format we're targeting.
- Everything under `projects/`, `third_party/`, the sound packs and the models is git-ignored. This clone has code and docs only: no voice model, no music model, no 25 GB of sound packs. Don't try to re-download them without asking me.

## Goal
Make "In This Town" style YouTube Shorts in **Roblox Studio**, driven by you through Roblox's official Studio MCP server.

The format:
- Opens with "In this town, [one strange rule]."
- The rule escalates every 5 to 8 seconds.
- The twist: the narrator is the exception.
- First-person narrator, Roblox avatars, a cozy town, 45 to 60 s, 9:16.

My niche is real estate. The house is the prop and the lesson stays quiet. Use wacky what-ifs, never bland and never a skit.

## First film
Adapt the script we already made, "Every share doubles your house". It's in the section below.

The new version opens with: "In this town, every time someone shares your listing, your house doubles in size."

The twist: everyone's house grows except the narrator's... until their mum shares it.

## Step 1: setup (do this before any film work)
1. Check that Roblox Studio is installed. If it isn't, tell me; I'll install it myself.
2. Have me turn on Studio's MCP server: Studio → Assistant settings → MCP Servers. Then follow the Claude Code instructions that panel shows. Docs: https://create.roblox.com/docs/studio/mcp. The official server code is https://github.com/Roblox/studio-rust-mcp-server.
3. Confirm the connection works by reading the open place.
4. Install yt-dlp (`brew install yt-dlp`, after asking me first). Then pull 3 to 5 popular "In This Town" shorts plus one "make In This Town shorts with Claude" tutorial. Video IDs that were found:
   - `uIqUz_-RrlQ`, `OG0Ki3N0JKw`, `qGhhl_mp5Pk` (tutorials)
   - `_NGeXz3XtKQ`, `dsdidLs4Tgk`, `-0WkcIAWElU` (compilations)

   YouTube blocked downloads from the cloud. It should work from my home connection. Extract frames, look at them, and write down the real look: framing, camera moves, lighting, text style, cut rhythm, voice style, music. Add your findings to the trend note.

## How a film gets made
- You build the set and avatars, and script the animation, camera and lighting in Luau through MCP.
- I press Play and screen record (Cmd+Shift+5 or OBS), with the Studio viewport set to portrait.
- Studio runs in real time, so plan simple scenes. The Air is fanless and has 8 GB of RAM.

## Voice, music and mixing
- These tools are Python and need more RAM than this Mac has. Do them in a cloud session, or with ElevenLabs if I have a paid plan.
- The kit's `tools/` scripts (prep_voice, word_timings, mix, finish, check_delivery) can run locally only if I allow Python for this project. Ask me which.
- My chosen narrator is "voice C": VoxCPM2 cloned from a designed reference voice. That model lives in the cloud session, not here.

## Rules
- Don't post, upload, sign in or accept terms for me.
- Ask before downloads over a few hundred MB, and before spending money.
- No Roblox logo or trademarked branding in titles. Read Roblox's current terms on video use, and tell me if anything limits monetized posts.
- Look at your own frames before calling anything done.
- Commit and push to the branch above.

## The share-doubling script (current version, cloud-recorded)
"On this planet, every time someone shares your listing... your house doubles in size. And you just got share number forty-three. Your house is now bigger than Earth. / Let's rewind. / Zero shares. A cozy thousand square feet. / Your mum shares it. Two thousand. Hello, guest room. / Ten shares... eighteen football fields of hallway. / Twenty shares. Bigger than Manhattan. / Thirty-seven... bigger than the entire United States. / Luckily, every kid gets their own bedroom. Unluckily... they're in different time zones. / Forty-three. The whole planet is your living room. Eight billion roommates... and one bathroom. / Here's the thing. Likes add up. Shares multiply. / So don't just ask for a like. Ask for the share. / After all... it started with your mum."

The maths: 1,000 sq ft × 2^n.
- 10 shares: 17.8 football fields
- 20 shares: 37.6 sq mi (Manhattan is about 22.7)
- 37 shares: 4.93M sq mi (the US is about 3.8M)
- 43 shares: 315M sq mi (Earth is about 197M)

Start with Step 1 and report back before building anything.
