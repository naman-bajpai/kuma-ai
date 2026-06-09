# Kuma AI

## Context-Aware AI B-Roll Generation Platform for Short-Form Creators

# Overview

ReelForge AI is an AI-powered video editing platform built specifically for short-form creators on Instagram Reels, TikTok, YouTube Shorts, and similar platforms.

The platform allows creators to upload a talking-head video and automatically generates visually consistent AI images and videos that can be inserted throughout the content as B-roll.

Unlike traditional editing tools that rely on generic stock footage or literal keyword matching, ReelForge analyzes:

* The spoken content
* The creator's visual style
* Facial expressions
* Environment
* Lighting
* Aesthetic tone

The system then generates custom visuals using Luma AI models that match both the transcript and the creator's existing visual identity.

The result is a fully editable AI-assisted video timeline that dramatically reduces editing time while producing higher-quality content.

---

# Problem Statement

Current creator tools have major limitations.

## Existing Workflow

Creator records video

↓

Imports into editing software

↓

Finds B-roll manually

↓

Downloads assets

↓

Edits timeline

↓

Exports

This process can take several hours per video.

## Existing AI Solutions

Tools such as:

* OpusClip
* Captions.ai
* Descript

can:

* Generate captions
* Reframe content
* Detect highlights

However they typically use:

* Generic stock images
* Generic stock videos
* Literal interpretations

Example:

Transcript:

"I crashed our entire database"

Current tools:

Show random database stock footage.

Desired output:

Generate cinematic database servers collapsing with visual style matching the creator's brand.

---

# Core Value Proposition

## Context-Aware B-Roll Generation

The system combines:

### Transcript Context

What the creator is saying.

### Visual Context

What the creator looks like.

### Environment Context

Where the creator is recording.

### Style Context

Overall aesthetic.

### Emotional Context

Detected mood and tone.

These signals are merged into a single AI prompt generation pipeline.

Generated visuals feel native to the creator's content rather than inserted from an unrelated source.

---

# Example Workflow

Input:

Creator talking in neon-lit studio.

Transcript:

"Then our entire server cluster went down."

Visual Analysis:

* Purple lighting
* Dark environment
* Cyberpunk aesthetic

Generated Prompt:

"A cinematic close-up of futuristic server racks blinking red and fading into darkness, neon purple lighting, cyberpunk atmosphere, photorealistic, 4K"

Generated Output:

Custom AI video matching creator's environment.

---

# Primary Features

## Automated Transcription

Uses Whisper.

Outputs:

* Full transcript
* Word timestamps
* Sentence timestamps

Example:

{
"text": "our servers crashed",
"start": 10.2,
"end": 11.4
}

---

## Visual Style Analysis

Extracts frames from uploaded video.

Analyzes:

* Lighting
* Color palette
* Background
* Camera angle
* Lens characteristics
* Subject positioning

Produces:

Visual Style Signature

Example:

{
"lighting": "moody",
"colors": ["purple", "black"],
"style": "cyberpunk",
"camera": "talking head"
}

---

## AI Context Compiler

Combines:

Transcript
+
Visual Style Signature
+
Creator Metadata

Into:

Structured Generation Prompt

This becomes the secret sauce of the platform.

---

## Automatic Scene Detection

LLM identifies:

* Important hooks
* Metaphors
* Story moments
* Emotional peaks

Potential B-roll insertion points.

Example:

0:05 → Startup failure story

0:12 → Database crash

0:18 → Customer growth

Each becomes a generation task.

---

## Luma Asset Generation

### Images

Generated using Photon.

Used for:

* Quick overlays
* Cutaways
* Motion graphics

### Videos

Generated using Dream Machine / Uni-1.

Used for:

* Cinematic B-roll
* Scene transitions
* Visual storytelling

---

## Timeline Editor

Users receive:

Editable timeline

Containing:

* Original video
* Generated images
* Generated video clips

Users can:

* Drag clips
* Resize clips
* Cut clips
* Delete clips
* Replace clips
* Regenerate clips

---

## Regenerate Asset

User clicks:

Regenerate

System:

Shows original prompt

↓

User edits prompt

↓

Photon generates variants

↓

User selects preferred image

↓

Image passed into Uni-1

↓

New animated clip created

---

## Final Export

Export assembles:

* Original footage
* AI clips
* Audio
* Captions

Using FFmpeg.

Outputs:

* 1080x1920 Reel
* TikTok format
* Shorts format

---

# System Architecture

## Frontend

Technology:

* Next.js
* TypeScript
* Tailwind
* Zustand

Responsibilities:

* Upload videos
* Timeline editing
* Preview rendering
* Prompt editing
* Project management

---

## Backend

Technology:

* FastAPI

Responsibilities:

* Authentication
* Project management
* Timeline storage
* AI orchestration
* Job scheduling

---

## Database

Technology:

PostgreSQL

Stores:

* Users
* Projects
* Asset metadata
* Timeline JSON
* Generation history

---

## Object Storage

Technology:

AWS S3

Stores:

* Uploaded videos
* Extracted frames
* Generated images
* Generated videos
* Final exports

---

## Queue Layer

Technology:

Redis

Responsibilities:

* Job scheduling
* Worker communication
* Progress tracking

---

## Worker Services

### Whisper Worker

Processes:

Audio transcription

Outputs:

Transcript + timestamps

---

### Visual Analysis Worker

Processes:

Frame extraction

Outputs:

Visual Style Signature

---

### Context Compiler Worker

Processes:

Transcript + style

Outputs:

Generation prompts

---

### Luma Worker

Processes:

Prompt execution

Outputs:

Generated images and videos

---

### Export Worker

Processes:

Final rendering

Outputs:

Finished reel

---

# Timeline Data Model

```json
{
  "project_id": "proj_001",
  "aspect_ratio": "9:16",
  "tracks": {
    "primary_video": [],
    "b_roll": [],
    "captions": []
  }
}
```

Each clip contains:

```json
{
  "id": "clip_1",
  "type": "video",
  "timeline_start": 10.5,
  "timeline_end": 14.0,
  "source_trim_start": 0,
  "source_trim_end": 3.5,
  "prompt_used": "cinematic servers crashing"
}
```

# Editing Philosophy

Never edit source media immediately.

All edits are:

Metadata changes

Only.

This allows:

* Instant UI updates
* No expensive renders
* Better scalability

Real rendering only occurs during export.

# AI Cost Optimization

## Asset Cache

Hash:

Prompt + Style Context

Example:

hash(prompt + vibe)

If asset already exists:

Return cached result.

Avoids duplicate Luma charges.

## Multi-Step Generation

Instead of:

Generate video immediately

Do:

Photon image generation

↓

User selection

↓

Video generation

Reduces wasted video generations.

# Real-Time Updates

Frontend connects via WebSocket.

States:

QUEUED

↓

TRANSCRIBING

↓

ANALYZING

↓

GENERATING

↓

READY

↓

EXPORTING

↓

COMPLETE

Users always see progress.

# Future Features

## AI Video Editing Agent

User says:

"Make this more cinematic"

Agent modifies timeline automatically.

## Auto Zooms

Detect emphasis.

Add:

* Punch-ins
* Zoom effects
* Camera movement

## AI Sound Effects

Generate:

* Ambient sounds
* Impact effects
* Background atmosphere

## Brand Kits

Creator profile stores:

* Colors
* Fonts
* Prompt style
* Visual identity

Applied to every generation.

## Multi-Creator Teams

Shared workspaces.

## Collaborative Editing

Google Docs-style editing for reels.

# MVP Scope

Must Have:

* Upload video
* Whisper transcription
* Frame extraction
* Style analysis
* Prompt generation
* Photon image generation
* Uni-1 video generation
* Editable timeline
* Regenerate flow
* FFmpeg export

Nice To Have:

* Teams
* Collaboration
* Auto zooms
* AI editing agent
* Brand kits

# Why This Product Wins

Current tools automate editing.

ReelForge automates storytelling.

Instead of finding stock footage, creators receive custom AI visuals that match their exact content, environment, and aesthetic.

The combination of transcript understanding, multimodal style analysis, Luma generation, and editable timelines creates a workflow that can reduce editing time from hours to minutes while producing higher-quality short-form content.
