# SkillList

The Skills page: one card per area in a two-column grid. Clinical and research skills are divided lists; technical tools are chips in a full-width card.

## Markup
`div.skills-grid` of `div.card` (`h2.title-2.card-title` + `ul.skill-list.divided.body-6`); the tools card adds `wide` and holds a `ul.chip-row`. One column under 768px.

## Rules
- Skills are concrete practices ("Perioperative documentation", "Literature review (PubMed, Google Scholar)"), never ratings or percentages.
- Tools are proper names as their makers write them: "NumPy", "Pandas".
