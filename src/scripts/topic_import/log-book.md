# Topic Import — Log Book


## Long-term goal

Build a scalable AI-assisted system for managing Fommes' canonical topics, taxonomy and relationships as the knowledge base grows.

The system should make it possible to:

* create and maintain large numbers of TopicPages consistently;
* understand the existing topic collection before adding or changing topics;
* identify whether a proposed topic already exists, overlaps with another topic, or belongs within a broader concept;
* maintain topic clusters and polyhierarchical relationships as new knowledge is added;
* discover and add relationships that were not known when earlier topics were created;
* keep generic taxonomy (`broader`, `related`) separate from richer semantic relationships;
* prepare or revise TopicPage content while maintaining a consistent definition and writing style;
* let AI propose content, taxonomy and relationship changes without making production itself the AI workspace;
* apply approved changes to Wagtail through a controlled, repeatable import process.

Wagtail production remains the authoritative state of the topic system.

The intended management loop is:

```text
Current production topics + relationships
                ↓
        AI working context
                ↓
Review existing structure and new topics
                ↓
Propose content + taxonomy + relationships
                ↓
        Approved import package
                ↓
             Wagtail
                ↓
Updated topics + relationships become
the starting state for the next cycle
```

The long-term objective is therefore not simply to automate TopicPage creation. It is to give AI enough structured knowledge of the **current topic system** to help manage its evolution coherently over time, while keeping changes reviewable and production under explicit control.


## Current state

Working:

* `TopicPage` import to production is operational.
* JSON can create new TopicPages and update existing ones.
* `summary` and `body` import correctly.
* Body uses the `PillarBlock` StreamField structure.
* Topic relationships can be imported.
* `broader` and `related` taxonomy relationships are operational.
* Existing richer semantic relationship types remain available.
* Existing relationships are safely skipped on rerun.
* Dry-run mode works.
* Production imports have been successfully tested.
* Canonical new TopicPages currently use the `Topics` parent (`id=601`).
* `dump_topic_pages.py` provides an English-only production inventory.
* Its content mode can also return summary and body.

Permanent working directory:

```text
src/scripts/topic_import/
```

Current files:

```text
README.md
import_topics.py
example_topics_import.json
fommes_topics_import_v1.json
dump_topic_pages.py
log-book.md
```

## Still to do

### 1. Production Topic Registry

Create a structured export of the current canonical TopicPages containing at minimum:

* Wagtail ID
* title
* parent ID
* topic type
* summary
* relationships

This should become the standard input given to AI before preparing a new topic batch.

### 2. Relationship export

Extend production retrieval so the AI receives the existing topic graph, not only the TopicPages themselves.

This prevents duplicate, contradictory, or unnecessary relationships.

### 3. Repeatable AI workflow

Define the minimal files/data supplied at the start of a new AI topic-management session.

Likely baseline:

```text
README.md
log-book.md
current Topic Registry
```

The AI should then be able to prepare the next import JSON without relying on previous chat history.

### 4. Scale gradually

Do not redesign the importer unless an actual limitation appears.

Add capabilities only when required by real TopicPage management work.

## Working principle

Keep responsibilities separate:

```text
Wagtail          = production source of truth
Topic Registry   = current state supplied to AI
AI               = content + taxonomy preparation
Import JSON      = proposed changes
import_topics.py = controlled application of changes
README.md        = stable operating instructions
log-book.md      = current state and next work
```

Update this log when the workflow materially changes or a planned step is completed.
