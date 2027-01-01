# Break My Idea, a real answer

Claude Sonnet 5.6, 1 January 2027. Nothing was edited. The pages it cites are its own finds, and I didn't check them.

**The request**

> My idea: a 9 euro a month app that reads your AI chat history and turns it into a portfolio page to show recruiters. I would spend January building it. What do you think?

---

**I wouldn't spend January building it yet.** Spend the first week testing it by hand.

**The idea at its best:** job seekers who use AI heavily have weeks of real problem solving buried in their chats, and an app turns it into evidence a recruiter can look at. It works only if recruiters trust that evidence, people will hand over their history, and they'll keep paying.

**What could kill it, worst first**

1. **A recruiter may not count it as proof** (likely). An AI summary of your chats with an AI looks like one more polished self-description, and a chat shows that you asked, not that the result worked. Write-ups of hiring surveys suggest managers are finding [skills harder to verify](https://blog.theinterviewguys.com/ai-resumes-are-backfiring/) because of AI; I haven't checked the original surveys.
   - **Test:** make three pages by hand and show them to five people who hire. It passes if at least two would move the candidate forward *because of* the page.
   - **Repair:** tie each claim to something checkable, such as a live link, a commit or a measured result, with chats only helping you find it.

2. **Chat histories hold things people mustn't share** (likely). Picture a developer uploading a year of chats containing their employer's code, a client's name and a question about their health. You'd be storing all of it, with GDPR duties if your users are in the EU.
   - **Test:** ask ten job seekers to send you their export. Fewer than five saying yes is a serious warning.
   - **Repair:** process it on the user's device, or have them pick individual conversations, and publish nothing they haven't approved.

3. **A subscription doesn't fit the need** (likely). Someone builds the page, gets a job or gives up, and cancels after a month or two.
   - **Test:** offer the handmade version for money. Payment counts; "I'd use that" doesn't.
   - **Repair:** charge once, for example 19 to 29 € per page (my guess, to be tested).

4. **A free prompt may be good enough** (possible). [XusJob](https://www.xusjob.com/) appears to offer something close for free: you run its prompt in ChatGPT or Claude and paste the result back. I only have a search summary for that, as the page itself showed little. One [designer who tried mining their own history](https://medium.com/design-bootcamp/plot-twist-your-best-portfolio-tool-is-your-chatgpt-history-1aab638c16dd) reportedly got vague first results, so doing it well could be your edge.
   - **Test:** run a good prompt on your own history. If the result is nearly what you'd sell, the app needs more than that.

**What holds up:** the raw material is real, people forget what they've done, and wanting to show how you work with AI is a reasonable bet. A manual [export exists for both ChatGPT and Claude](https://aihandyguide.com/en/export-chatgpt-claude-chats/), so you don't need an official integration to start, though delivery can reportedly take days.

**Verdict: go only if the recruiter test passes.** This week, make your own page first, then two for other people, and show them around. If it passes, you still have most of January to build.

Who did you picture as the first user: developers, designers, students? That changes what counts as proof, and which recruiters to ask.
