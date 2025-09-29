Fade Controller System - Project Recap
Goal
Create a universal, reusable fade-in/fade-out system for animation projects using Blender drivers with centralized control.
Desired Architecture
1. Master Controller System

Fade_Controller empty with global type definitions:

type_1_frames = 6 (short fade)
type_2_frames = 12 (medium fade)
type_3_frames = 24 (long fade)
type_4_frames = 0 (no fade)



2. Object Assignment

Objects get fade_type = 1/2/3/4 (just a number reference)
Objects don't store duration - only reference the global type
Change controller → all objects of that type update automatically

3. Duration Detection Methods Explored

Keyframe detection: Failed - keyframes were lost/corrupted
Marker-based: Promising - timeline markers define slide ranges
Manual frame assignment: Rejected - not automatic enough

4. Target Application

Slides: Collection-based objects needing timeline visibility control
Timeline objects: GN, particles with clear start/end frames
Nested elements: Particles within GN objects (hierarchical fade)

Technical Challenges Encountered
1. Driver Expression Syntax

Multi-line driver expressions caused syntax errors
Variable references failing in expressions
Inconsistent driver evaluation

2. Variable Setup Issues

Incorrect data_path syntax for custom properties
Driver variables not finding target properties
Variable clearing methods incompatible across Blender versions

3. Material/Alpha Channel Problems

Drivers setting alpha to 0 (invisible) unexpectedly
Driver expressions evaluating incorrectly
Materials losing drivers or becoming corrupted

4. Object State Management

Animation data corruption during driver creation
Keyframes disappearing when scripts run
Inconsistent marker detection results

What Worked Partially

✅ Fade_Controller creation with global types
✅ Timeline marker detection and parsing
✅ Object property assignment (fade_type)
✅ Basic driver structure creation

What Failed Repeatedly

❌ Driver expression evaluation
❌ Variable-to-property linking
❌ Consistent alpha channel control
❌ Marker-to-duration conversion in drivers

Industry Research Needed
Reference Areas to Investigate

Professional Blender fade systems in production pipelines
Driver best practices for complex expressions
Animation property management in large projects
Material alpha automation techniques
Timeline/sequencer integration approaches

Specific Blender Resources to Find

Production-tested driver templates
Material node automation examples
Timeline marker workflow documentation
Property management addon studies
Animation pipeline case studies

Alternative Approaches to Research

Geometry Nodes fade systems
Animation Nodes for property control
VSE (Video Sequencer) integration
Python addon frameworks for fade management
Custom property panels for centralized control

Next Session Strategy

Research industry solutions first before coding
Start with minimal working example (1 object, 1 driver)
Test driver expressions in isolation before system integration
Use proven driver patterns from references
Build incrementally - don't attempt full system at once

The concept is solid, but the technical implementation needs industry-proven approaches rather than experimental scripting.