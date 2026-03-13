# Example Output — Experiment Brief

## Input used

> "If we add customer testimonial videos to our pricing page, we'll increase plan upgrades because prospects will see real results from similar companies before making a purchase decision."

---

## Experiment Brief

### Hypothesis

Adding 2-3 customer testimonial videos (60-90 seconds each, featuring named customers with specific metrics) to the pricing page will increase the pricing page to plan upgrade conversion rate by at least 15% relative, because prospects who see quantified outcomes from comparable companies are more likely to commit to a paid plan.

### Funnel Stage

**Revenue** — this targets visitors who have already reached the pricing page and are evaluating whether to upgrade.

### Primary Metric

| Metric | Current baseline | Target |
|--------|-----------------|--------|
| Pricing page visitor to plan upgrade conversion rate | 3.2% | 3.7% (+15% relative) |

### Secondary Metrics

| Metric | What it tells us |
|--------|-----------------|
| Average time on pricing page | Whether visitors actually watch the videos or scroll past them |
| Video play rate | % of pricing page visitors who click play on at least one video |
| Video completion rate | Whether the videos hold attention or drop off early |
| Plan selection distribution | Whether testimonials shift upgrades toward higher-tier plans |
| Time from pricing page visit to upgrade | Whether the decision happens faster (same session vs. return visit) |

### Test Design

**Format:** A/B test — 50/50 traffic split on the pricing page.

| Variant | Description |
|---------|-------------|
| **Control (A)** | Current pricing page — plan comparison table, feature list, FAQ section. No video content. |
| **Treatment (B)** | Same pricing page with a "What our customers say" section added directly below the plan comparison table. Contains 3 testimonial videos (one per target vertical), each 60-90 seconds. Each video shows: customer name, title, company, logo, and one specific metric ("We reduced onboarding time from 3 weeks to 4 days"). Below each video: one-line text quote + company logo. |

**Steps:**

1. Select 3 existing customers willing to record a short video. Pick one from each of the top 3 verticals to maximize relevance across visitor segments.
2. Record and edit videos to 60-90 seconds. Each must include at least one named metric or outcome.
3. Build the treatment variant in the CMS. Place the testimonial section between the plan comparison table and the FAQ — above the fold on desktop, one scroll on mobile.
4. Configure the A/B test in the experimentation tool (LaunchDarkly, Optimizely, or equivalent). Set 50/50 split, assign by visitor cookie to ensure consistent experience across sessions.
5. QA both variants on desktop, tablet, and mobile. Verify video loads, plays, and doesn't break page layout.
6. Launch the test. Monitor daily for the first 3 days to catch technical issues (video loading errors, layout breaks, tracking failures).
7. Run for the full duration regardless of early results. Do not peek and stop early.
8. Analyze results at the end of the test window.

### Audience and Sample Size

| Parameter | Value |
|-----------|-------|
| Audience | All pricing page visitors (logged in and anonymous) |
| Estimated weekly pricing page traffic | 4,200 visitors |
| Required sample size per variant | 5,500 visitors (calculated for 80% statistical power, 5% significance level, detecting a 15% relative lift from 3.2% baseline) |
| Total sample needed | 11,000 visitors |

### Duration

**3-4 weeks.**

At 4,200 visitors per week, reaching 11,000 total takes approximately 2.6 weeks. Running for 3-4 weeks ensures the sample includes at least one full business cycle (weekday vs. weekend traffic patterns) and accounts for any traffic dips. Do not end the test mid-week.

### Success Criteria

The experiment is a success if:

- Pricing page to upgrade conversion rate increases by at least 15% relative (from 3.2% to 3.7% or higher) with p < 0.05
- Video play rate is at least 25% (confirming visitors engage with the content)
- No negative impact on page load time exceeding 500ms (measured via Core Web Vitals)

### Failure Criteria

The experiment is a failure if:

- Conversion rate change is less than 15% relative or not statistically significant at p < 0.05
- Video play rate is below 10% (visitors ignore the section entirely — placement or design problem)
- Page load time increases by more than 1 second (video assets are too heavy, degrading experience)
- Bounce rate on the pricing page increases by more than 10% relative (the added content pushes visitors away)

### Resources Needed

| Resource | Effort | Who |
|----------|--------|-----|
| Customer success: recruit 3 customers for video | 3-5 days | CS lead |
| Video production: record, edit, subtitle 3 videos | 5-7 days | Content team or freelance editor |
| Development: build treatment variant, integrate videos, set up A/B test | 2-3 days | Front-end developer |
| QA: cross-device testing | 0.5 day | QA or developer |
| Analytics: configure event tracking, build dashboard | 1 day | Analytics or growth |
| **Total estimated effort** | **12-16 days of work across teams, parallelizable to ~2 weeks calendar time** | |

### Risks

| Risk | Likelihood | Mitigation |
|------|-----------|------------|
| Customers decline or delay video recording | Medium | Start recruitment early. Have 5 candidates to get 3 confirmed. Offer a draft script to reduce friction. |
| Video load time degrades page performance | Medium | Lazy-load videos (don't auto-play). Use compressed formats. Set a hard 500ms load time budget. |
| Sample size not reached in 4 weeks due to traffic drop | Low | If traffic drops below 3,000/week, extend the test by 1 week. Set a hard cap at 6 weeks — if sample isn't met, analyze with the data available and note reduced statistical power. |
| Novelty effect inflates early results | Medium | Ignore the first 5 days of data in the final analysis. Run for the full duration even if early results look strong. |
| Winning variant has a vertical mismatch — testimonials resonate with some segments but not others | Low-Medium | Segment results by visitor industry (if trackable). If one vertical converts significantly higher, consider dynamic testimonial matching in a follow-up test. |
