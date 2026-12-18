# Selecting the health coverage sheets

## Rule
A sheet counts as health coverage if its SousThemePere is "Sécurité sociale",
or if its SousThemePere is "Santé" and its DossierPere is "Hospitalisation et
soins à domicile". The rule uses the classification tags of each sheet and
never a text search.

## Result
75 sheets, 63 from Sécurité sociale and 12 from the hospital folder of Santé.
(Confirm this number after running the script.)

## Why tags and not a text search
A search for "carte vitale" found 87 sheets, but many only mention the card in
passing, for example the identity check, the training account and the sheet on
stolen papers. The Theme tag tells them apart.

## Why not the whole theme "Social - Santé"
It also holds unemployment and social aid, which are not about health coverage.

## Why only one folder of Santé
The rest of Santé covers vaccines, addictions, pregnancy, Covid and similar
rules. Those are health topics, but they do not answer questions about paying
for care. The hospital folder is about care and what it costs.

## What I accepted
About 4 sheets that fit badly, such as travel health advice and the sheet on
getting antibiotics without a prescription. They rarely match a coverage
question, and excluding them would need exceptions that make the rule harder
to explain.