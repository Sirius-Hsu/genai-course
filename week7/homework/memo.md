# Memory Strategy Recommendation

Full history was the initial choice for a six-turn policy comparison because exact dates and cumulative instructions must persist. I would deploy summary compression for this workflow, with preservation of numerical constraints and source requirements.

All three final answers recovered the three meeting dates, target ranges, 50/25/25 basis-point cuts, and the 100-basis-point total. Each received a content-coherence score of five. Summary used 1,521 input tokens, compared with 2,181 for full history and 1,553 for slots: a 30.3% reduction relative to full history. These counts cover only the final answer call; planning and memory updates are excluded. Retrieved chunk selections also differed, so this comparison does not isolate memory cost.

Formatting remained imperfect. Summary's final answer contained an extra blank line, and slots violated the two-line rule in turns five and six. Full history maintained that format. A deployment would render validated answer and source fields as two lines.

A longer conversation with revised dates or numerical limits could lose an active requirement during compression. The proposed fallback is to reconstruct the task from the original user turns, confirm ambiguous requirements, and retrieve fresh evidence. This fallback remains a deployment proposal; the reported experiment used the recorded memory strategies without recovery.
