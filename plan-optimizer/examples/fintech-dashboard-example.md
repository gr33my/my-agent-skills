# Example: Optimizing a Fintech Dashboard Plan

**Initial (Poor) Plan:**
"Build a Next.js app with Tailwind and Shadcn/ui that shows different risk profiles for Savings, Bonds, and Crypto."

**Critique using plan-optimizer:**
* **Technical Traceability**: Needs Improvement. Doesn't link the components to the underlying logic.
* **Procedural Granularity**: Needs Improvement. "Build app" is too large of a step. It lacks atomic breakdown.
* **Verification Rigor**: Needs Improvement. It lacks a verification strategy for the crypto page's real-time volatility data.
* **Dependency Mapping**: Needs Improvement. Missing dependency mapping for the "Index Funds" slider functionality.
* **Risk Assessment**: Needs Improvement. Does not account for security auditing of the new Shadcn UI dependencies.

---

**Refined (Optimized) Plan:**

## Specify
Build a Personal Finance Risk Dashboard displaying dynamic risk profiles (Savings, Bonds, Crypto) and allowing users to visualize time horizon impacts via a slider.

## Clarify
(No current questions; assuming standard API data for crypto volatility.)

## Plan
We will use Next.js, Tailwind CSS, and Shadcn/ui for the frontend, with a minimal backend schema to support the four primary risk profiles.

## Tasks
1. **[M] Backend Logic**: Design the database schema for the four risk profiles (`Savings`, `Bonds`, `Index Funds`, `Crypto`).
   * *Verification*: Verify schema validity using a mock data generation script.
2. **[M] UI Scaffolding**: Use `npx -y create-next-app` to initialize the project in the current directory.
   * *Security Constraint*: Run `npm audit` immediately following initialization.
3. **[S] Component Library**: Set up the shadcn/ui components specifically for the "Index Funds" sliders and dark mode animations.
   * *Verification*: Render the components in isolation and verify functionality.
4. **[M] Integration**: Wire the time horizon slider to the projected returns logic.
   * *Verification*: Conduct a "Browser Recording" session to visually verify that adjusting the slider updates the projected returns dynamically.

## Analyze
* **Risks**: Calling live crypto APIs may rate limit.
* **Mitigation**: We will mock the crypto data for the initial implementation phase to ensure reliable verification.
