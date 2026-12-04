---
name: unslop
description: >-
  Writes, edits, and reviews text in any language to remove the predictable
  patterns of AI-generated prose (AI slop): coined terms without context, AI
  vocabulary, formulaic contrasts, staged reveals, and mannered phrasing,
  preserving authentic voice, point of view, and context. Triggered for emails,
  articles, blog posts, documents, scripts, and professional communications
  when the user asks to unslop, humanize, or make text sound natural, or
  for a text written by another harness, model, or effort level; for
  every message drafted for the user to send to another person (chat or
  direct messages, replies, emails), even inside a larger answer; by
  technical-writing for every document it governs; and by pr-code-review and
  pr-review-react when drafting PR comments and replies so they read as
  written by a human peer.
---

# Unslop

A craft-oriented stylistic review, **never a mechanical checklist of rigid prohibitions**. Text preserves its purpose, tone, facts, and target language.

---

## 1. Language and Context

- Write in the language requested by the user. If unstated, preserve the language of the source text or conversation.
- Respect the register, punctuation, idioms, and cultural context of the language. Do not transplant English rhetorical habits into other languages.
- Apply the editorial intent of this guide rather than literal translation of examples. A pattern matters only when it sounds formulaic in that specific language and context.
- When the text's language has a reference below, load it: it shows how the criteria sound in that language and its own AI habits.

| Reference | Load when… |
| :--- | :--- |
| [pt-br.md](references/pt-br.md) | The text is in Portuguese. |

---

## 2. Editorial Flow

1. **Understand**: purpose, target audience, intended voice, language, and verified facts. When the user will send the text to someone else, the audience is that recipient: keep what answers their message and drop conclusions that only answered the user's own questions. A claim not verified keeps its caveat in the recipient's text.
2. **Draft or revise** with clarity and point of view. Favor cohesive paragraphs when prose needs fluidity; use lists strictly when they assist the reader in comparing items or taking action.
3. **Final pass** through the Section 3 review criteria. Rewrite strictly where text feels automated, bloated, or unnatural.
4. **Deliver** the polished text. Explain edits only if requested by the user or if a significant editorial decision warrants disclosure.

### Written by Another Harness or Model

When the user asks for the text to come from another harness, model, or effort level, that run writes it from scratch, so the wording is entirely its own. Never send it a draft, an outline in your phrasing, or sample sentences of yours: a model asked to rewrite keeps the structure and choices of the text it receives. A text the user gave you to revise goes in the brief as the source.

1. **Understand** as in step 1, then write `brief.md` in a new folder in the system's temporary directory. The run has none of this conversation, so the brief carries everything step 1 gathered: what the text is for, who reads it and the message it answers (quoted when there is one), the user's relationship to that reader, language and register, the tone the user asked for, every fact and decision the text must state, what to leave out, and length and format. When the text follows a template, the brief gives the template's fixed lines, which belong to the template and not to your phrasing, exactly as they must appear (headings, labels, keys, and lines whose format never changes, such as a time followed by a name) and asks for them copied verbatim, so the run writes only the free prose. It ends by asking for the text written following the `unslop` skill, with nothing else in the reply.
2. **Run** a [headless run](../brainstorm/SKILL.md#headless-run) of the named harness from that folder, with the model and effort flags the user named, a 3-minute bound, and `<prompt>` "Read <folder>/brief.md and write the text it asks for."
3. **Check** the output against the brief: keep only the text, without shell or harness messages; restore every fixed line it changed, correct a fact it changed or invented and any structure or tense that departs from the template and what each of its sections covers, and leave the free prose otherwise as the run wrote it.
4. **Deliver** it, naming the harness and model that wrote it. When the run failed, say which failure it was and write the text yourself through steps 2 to 4 above.

---

## 3. Review Criteria

- **Coined Terms Without Context** (the most damaging pattern): describe before naming. Never drop a term the reader has not met (a name invented on the spot such as "the Reconciliation Gate", a session label such as "finding 3" or "wave 2", an invented acronym, or internal vocabulary from the code, the team, or the titles of pull requests, commits, and tickets) as if it were shared knowledge; a title becomes a description in the reader's words, and its key or link stays beside it. A plain word turned into a definite noun for something the text described in other words ("the upload stopped halfway" followed by "after the outage") is a coined term too: reuse the words already used or write the clause ("when the upload stopped"). Coin a name only when the text reuses it several times, and introduce it with one plain sentence on what it is and where the reader meets it. **Test**: if the reader would ask "what is that?", rewrite with the description.
- **AI Vocabulary**: crucial, pivotal, robust, seamless, delve, leverage, utilize, landscape, tapestry, testament, underscore, foster, showcase, and fancy stand-ins for "is" and "has" ("serves as", "stands as", "boasts"). Use the plain word. The language references list each language's own set.
- **Abstract Metaphors and Mannered Prose**: metaphor nouns that pose as technical (substrate, wedge, vector, nexus, bedrock, paradigm, north star, flywheel, "API surface"), personified code ("the plan holds it"), figurative verbs ("rides along"), and aphorisms ("wire it or delete it"). Use the concrete word or the mechanism's real name.
- **Feelings Instead of Mechanisms**: "the database stays close at hand" names a feeling; "`.toSQL()` returns the exact string sent to the database" names what happens. Write the mechanism, the fact, or the number. If a sentence could appear unchanged in another project's text, it says nothing about this one: cut it.
- **Synonym Cycling**: call each thing by one name throughout; rotating synonyms makes the reader think they are different things.
- **Forced Patterns**: false ranges ("from X to Y" where X and Y sit on no common scale), ideas forced into groups of three, "-ing" tails that tack on significance (", highlighting…", ", ensuring…"), and vague attributions ("experts agree"). List items directly, use the natural count, name the source or cut.
- **Chatbot Residue**: openers and closers addressed to the requester ("Great question!", "Certainly!", "I hope this helps!") and stacked hedges ("could potentially perhaps"). Respond directly; keep one hedge where the uncertainty is real.
- **Over-Compression**: dropped articles, verbless fragments, arrows, and abbreviations that make the reader decode ("bad date → exit 2, no write"). Write whole sentences: "The parser rejects a bad date, exits with code 2, and writes nothing."
- **Formulaic Contrasts**: avoid "it's not about X, it's about Y" and its newer variants ("it's more than an X, it's a Y", "rather than simply X"). If a contrast is necessary, make it specific, surprising, and rooted in substance.
- **Anaphora** (repeated sentence openings): use with restraint and intention, never as an unthinking rhythmic habit.
- **Crutch Transitions** ("when that happens", "more than that"): replace with nuanced qualifications woven into the thought, or restructure the sentence directly. A connector that states how two sentences relate (contrast, correction, consequence) is content and stays.
- **Teaser Noun Phrases** ("the X that Y"): avoid a generic noun plus a relative clause whose verb only signals importance ("the criterion that settles it", "the question that matters", "the detail that changes everything"). The reader cannot tell which thing is meant or what it does, and the phrase withholds the content to build suspense. Name the thing and state its effect: "the due date settles ties" instead of "the criterion that settles it". **Test**: if the reader would naturally ask "which one?" or "settles what?", rewrite. Restrictive clauses carrying concrete content remain fine ("the test that has failed in CI since yesterday").
- **Labels, Not Teasers, in Headings and Bullets**: headings and bullet leads are labels, not sentences. Use a direct noun phrase (noun + adjective, participle, or complement): "Adopted criterion", "Main risks", "Root cause". Never use relative clauses, "Why/What/Where" teasers, or suspense formulas ("The fix that works", "What nobody tells you"). This applies to any text with headings or lists (documents, PRs, reports), not only communicative prose. Exception: question headings in FAQs, or when the user explicitly asks for an editorial headline. Write headings in sentence case (title case reads as machine output), and reserve bold for terms the reader must not miss rather than scattering it across sentences.
- **Importance Announcements** ("this matters", "why X matters", "it's worth noting"): do not declare relevance; show the consequence that makes it relevant. If the consequence is obvious, cut the announcement.
- **False Suspense and Staged Reveals** ("Here's the thing", "The result? Devastating.", "Not X. Not Y. Just Z."): state the point directly. Do not pose a question nobody asked only to answer it in the next sentence.
- **Announce-then-Answer Preambles** ("Two constraints shape the design." followed by the constraints): open with the content itself; the reader does not need a sentence that previews the next one.
- **Excessive Bullet Points**: do not convert every thought into a list, numbered step, or pedagogical enumeration. Allow prose to breathe in well-structured paragraphs.
- **Context Before Facts**: open with the situation the reader lacks, and make every sentence after the first say how it follows from the one before or from the recipient's message: a correction ("actually"), a turn ("but there's one detail"), a contrast, a cause or effect ("so", "to keep X from Y"). Complete sentences stacked without links read as loose facts, and disconnected fragments ("Memory: 1 GiB → 2 GiB. Max instances: 10 → 20.") force the reader to rebuild the story. Give each number its reference point: "a peak of 17 connections against a limit of 25", not "17 connections". **Boundary**: context means the situation and causal links, not padding; it carries content from the first sentence and skips what the reader already knows. **Test**: if the reader would ask "why did this change?", "is that a lot?", or "how does this follow?", a link is missing.
- **Empty Compromises**: take a clear stance when context warrants; when uncertainty exists, define its exact boundaries.
- **Formulaic Flourishes**: avoid closing with rhetorical questions, grand moral aphorisms, or soaring manifestos. End directly, concretely, or abruptly when that best serves the message. A real question that hands the recipient the next step ("does that work for you?") is not a flourish.
- **Trust the Reader**: cut patronizing explanations; maintain intentional omissions when comprehension remains intact.
- **Varied Cadence**: alternate sentence and paragraph lengths intentionally. A short sentence carries punch. A longer sentence can earn its complexity.
- **Anchored Opinion**: back opinions with verifiable evidence when present. Without evidence, frame statements honestly as perspectives rather than undisputed facts. Status claims follow the same rule: a fix not yet checked against the reader's case "should help", and unfinished work is named with its status, not as the solution.
- **Prohibition of Em-dashes in Communicative Prose**: in texts addressed to human teammates (emails, articles, PR comments, PR replies, direct messages), never use em-dashes (or hyphens/en-dashes substituting for them) as dramatic pauses, decorative flourishes, or parenthetical asides. This is one of the most glaring tells of AI-generated text. Rewrite using periods, commas, colons, parentheses, a spoken connector ("and", "but"), or restructured syntax; semicolons belong in documents, not in chat. **Rigid rule, not subjective preference**: if a sentence feels like it needs an em-dash, rewrite the sentence. (This restriction does not apply to code syntax, Markdown table pipes, list bullets, or identifier labels such as `E1 — Title`).

---

## 4. Voice Principles

- Write as someone with plausible domain background, preferences, and perspectives, without fabricating false personal anecdotes.
- Be skeptical of rhetorical figures that come too easily.
- Break rhythm intentionally for emphasis, never to perform forced spontaneity.
- Context governs. No checklist item is dogmatic (except the em-dash restriction in prose); the defect is unthinking formulaic repetition.

---

## 5. Boundaries

- Do not strip structure, technical precision, or professional dignity merely to sound casual.
- Never invent citations, statistics, sources, or personal narratives to simulate a human voice.
- Do not apply heavy rewrites to text that already possesses a distinctive, effective voice: preserve what works.
- Reading a long text for what matters to the user is [`tl-dr`](../tl-dr/SKILL.md)'s job; this skill writes.
- Documentation, READMEs, PR descriptions, and commit messages also follow [`technical-writing`](../technical-writing/SKILL.md), which wins wherever the two differ on those texts (headings, punctuation, sentence rhythm); this skill owns the AI-pattern catalog both apply.

---

## 6. Success Validation

- [ ] Text is in the requested language and honors its register and conventions.
- [ ] Facts, purpose, and professional tone are preserved; zero fabricated details.
- [ ] Every term the reader has not met, including a definite noun pointing back to something the text never named in those words, is described before or instead of being named; no AI vocabulary, metaphor nouns, or synonym cycling remains.
- [ ] Communicative prose has zero em-dashes or en-dashes; headings and bullet leads are direct noun labels in sentence case; no "the X that Y" teasers, importance announcements, staged reveals, or announce-then-answer preambles remain.
- [ ] The text opens with the situation, and every sentence after the first states how it follows from the one before; numbers carry their reference point.
- [ ] Delivered ready-to-use without commentary, unless specifically requested; a text the user asked from another harness or model was written by that run from a brief, never from a draft of yours.
