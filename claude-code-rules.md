# Claude Code Rules - Project Memory

> **PURPOSE:** This file preserves project-specific rules and context for Claude Code.  
> Claude Code forgets between sessions - this is its permanent memory.  
> **LOCATION:** Keep this in project root so Claude can always find it.

---

## 🔧 Project Setup Rules

### Version Control
- **Git Flow:** ✅ ENABLED (default for this project)
  - Always use `git flow feature start [NAME]` unless explicitly told otherwise
  - Main branches: `main` (production), `develop` (active development)
  - Never commit directly to `main` or `develop`
  
- **Branch Naming Convention:** `kebab-case`
  - Features: `feature/relay-integration`, `feature/card-animations`
  - Hotfixes: `hotfix/critical-bug-name`

### Permissions & Confirmations
- **Default Permission Mode:** `ask-before-executing`
  - Always ask before: deleting files, modifying core systems, running migrations
  - Can proceed without asking: adding new features, creating files, refactoring
  
- **File Protection:**
  - NEVER modify: `.gitignore`, `LICENSE`, `README.md` without explicit permission
  - ASK before modifying: `ProjectSettings/`, scene files, prefabs with many references

---

## 🎮 Unity Project Specifics

### Project Type
- **Game:** Multiplayer Card Game
- **Unity Version:** [ADD YOUR VERSION]
- **Networking:** [Currently direct connection → migrating to Unity Relay]

### Architecture Patterns
- **Network Architecture:** [Client-Server / P2P - specify]
- **State Management:** [Describe your pattern once you establish it]
- **Card System:** [Describe structure - ScriptableObjects? MonoBehaviours?]

### Code Style
- **Naming Conventions:**
  - Private fields: `_camelCase` or `camelCase` [CHOOSE ONE]
  - Public properties: `PascalCase`
  - Methods: `PascalCase`
  - Events: `OnEventName`

- **Organization:**
  - Scripts location: `Assets/Scripts/[Category]/`
  - Categories: `Core/`, `Networking/`, `UI/`, `Cards/`, `Utilities/`

### Unity-Specific Rules
- **Scene Handling:**
  - ALWAYS backup scene files before major changes
  - Main scenes: [List your scene names]
  - Don't create new scenes without asking

- **Prefabs:**
  - Core prefabs location: `Assets/Prefabs/[Category]/`
  - Ask before modifying prefabs with >5 references

- **Assets:**
  - Import location: `Assets/ImportedAssets/[Package-Name]/`
  - Keep 3rd party assets separated

---

## 🚫 Never Do (Hard Rules)

### Code
- [ ] Never use `PlayerPrefs` for game state (use proper save system)
- [ ] Never use `FindObjectOfType` in Update loops
- [ ] Never hardcode server URLs (use ScriptableObject config)
- [ ] [Add your project-specific anti-patterns]

### Files
- [ ] Never delete meta files
- [ ] Never modify GUID in meta files
- [ ] Never restructure folders without asking

### Git
- [ ] Never force push
- [ ] Never commit directly to `main` or `develop`
- [ ] Never commit with "WIP" or "fix" as the only message

---

## ✅ Always Do (Best Practices)

### Before Starting
- [ ] Check if feature branch exists: `git branch --list feature/*`
- [ ] Confirm on `develop` branch before creating feature
- [ ] Read this file (claude-code-rules.md) first

### During Work
- [ ] Add XML comments to public methods
- [ ] Log important state changes for debugging
- [ ] Use namespace matching folder structure
- [ ] Test changes in Unity Play mode before committing

### After Completing
- [ ] Run Unity's console check (no errors/warnings)
- [ ] Check for broken prefab references
- [ ] Update relevant documentation
- [ ] Meaningful commit messages: `feat: add relay connection manager`

---

## 📚 Project-Specific Context

### Current State
- **Milestone:** [e.g., "Implementing networking layer"]
- **Active Features:** [List what you're currently working on]
- **Known Issues:** [List technical debt or bugs Claude should be aware of]

### Dependencies & Packages
- **Core Packages:**
  - Unity Netcode: [version]
  - DOTween: [version or "not installed yet"]
  - [Add others as you install them]

- **Planned Additions:**
  - Unity Relay (pending)
  - [Other planned packages]

### Technical Decisions Log
> Track important decisions so Claude doesn't suggest changing them later

| Date | Decision | Reason |
|------|----------|--------|
| [DATE] | Using Unity Relay instead of Photon | Lower cost, better Unity integration |
| [DATE] | [Add decisions as you make them] | |

---

## 🎯 Task-Specific Preferences

### When Adding Features
1. Create feature branch first
2. Analyze existing code structure
3. Ask about edge cases before implementing
4. Provide implementation plan for approval
5. Implement with tests/validation
6. Document what was added

### When Debugging
1. Reproduce the issue first
2. Identify root cause (don't just patch symptoms)
3. Explain what was broken and why
4. Fix with minimal changes
5. Add safeguards to prevent recurrence

### When Refactoring
1. ALWAYS ask permission first
2. Explain why refactor is needed
3. Show before/after comparison
4. Ensure backward compatibility
5. Update all references

---

## 🔄 Living Rules (Update These!)

### Communication Style
- **Verbosity:** [Concise / Detailed / Adaptive - choose your preference]
- **Explanations:** [Always explain / Only when asked / Only for complex changes]
- **Questions:** [Ask many clarifying questions / Infer and proceed / Mix]

### Learning Notes
> Add observations about what works/doesn't work with Claude Code in YOUR project

**What Works Well:**
- [Add successful patterns as you discover them]

**What Doesn't Work:**
- [Add things Claude struggles with in your specific context]

**Gotchas:**
- [Unity-specific or project-specific things Claude forgets]

---

## 📝 Template Responses

### When Uncertain About Project Rules
```
I see [SITUATION]. According to claude-code-rules.md, I should [ACTION].
However, [UNCERTAINTY]. Should I proceed with [PROPOSED APPROACH]?
```

### When Rules Conflict
```
I found a conflict between:
- Rule: [RULE 1]
- Need: [CURRENT NEED]

Options:
1. [OPTION A - follows rule strictly]
2. [OPTION B - adapts rule for this case]

Which should I do, or should we update the rules?
```

### When No Rule Exists
```
I don't see a rule for [SITUATION] in claude-code-rules.md.
I recommend [APPROACH] because [REASON].
Should I add this as a new rule?
```

---

## 🆘 Emergency Overrides

Sometimes you need to break the rules. Use these keywords:

- **`OVERRIDE: [reason]`** - Skip normal checks for this one task
- **`URGENT:`** - Hotfix mode, can commit to develop if necessary
- **`EXPERIMENT:`** - Create experimental branch, ignore some rules
- **`PROTOTYPE:`** - Quick and dirty, will rewrite properly later

Example:
```bash
git checkout develop
claude-code "OVERRIDE: need quick fix for demo. Add basic lobby screen directly to develop."
```

---

## 📋 Quick Reference Card

```
┌─────────────────────────────────────────────┐
│ BEFORE EVERY CLAUDE CODE SESSION:          │
├─────────────────────────────────────────────┤
│ 1. Read claude-code-rules.md (this file)   │
│ 2. On develop? → git checkout develop      │
│ 3. Create feature → git flow feature start │
│ 4. State the goal clearly                  │
└─────────────────────────────────────────────┘

┌─────────────────────────────────────────────┐
│ ASK PERMISSION BEFORE:                      │
├─────────────────────────────────────────────┤
│ • Deleting files                            │
│ • Modifying core systems                    │
│ • Changing architecture                     │
│ • Restructuring folders                     │
│ • Modifying scenes/prefabs heavily used     │
└─────────────────────────────────────────────┘

┌─────────────────────────────────────────────┐
│ UPDATE THIS FILE WHEN:                      │
├─────────────────────────────────────────────┤
│ • You make a technical decision             │
│ • Claude makes a repeated mistake           │
│ • You discover a new pattern/anti-pattern   │
│ • Project structure changes                 │
│ • New packages added                        │
└─────────────────────────────────────────────┘
```

---

**Last Updated:** [DATE]  
**Version:** 1.0  
**Project:** [YOUR PROJECT NAME]

---

## How to Use This File

**For You (Human):**
- Update this as you learn what works
- Add rules when Claude makes mistakes
- Keep it current with project reality
- Reference it when giving Claude instructions

**For Claude Code:**
- Read this file at the start of EVERY session
- Follow these rules unless explicitly overridden
- Suggest rule updates when you notice patterns
- Ask when rules are unclear or conflicting

**Remember:** This file is Claude's memory between sessions. Keep it accurate!