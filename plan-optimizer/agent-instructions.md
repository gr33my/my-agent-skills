# Agent Skill Creation Instructions

Take the below information and provide a plan for creating a new Skill.

# **Architectural Framework for Agentic Optimization: Engineering an Antigravity Skill for Implementation Plan Assessment and Refinement**

The emergence of agentic development environments, most prominently exemplified by the Google Antigravity platform, has fundamentally altered the structural relationship between the developer's intent and the terminal execution of code.1 As software engineering transitions toward a task-oriented paradigm, the primary challenge shifted from manual syntax construction to the orchestration of autonomous agents.4 In this landscape, the implementation plan serves as the vital technical contract that bridges the "trust gap" between a human architect and an agentic system.4 However, the efficacy of these systems is frequently constrained by the variable quality of initial plans, which may suffer from underspecification, missing dependencies, or insufficient verification criteria.6 To mitigate these risks, the development of a specialized Antigravity skill—designed to systematically review, assess, and improve these plans—is required to ensure high-fidelity outcomes in complex codebases.

## **The Foundations of the Antigravity Agentic Platform**

Antigravity operates as a fork of the open-source Visual Studio Code foundation, yet it represents a radical departure from traditional integrated development environments (IDEs) by prioritizing agent management over direct text editing.4 The platform is bifurcated into two primary windows: the Editor and the Agent Manager.4 While the Editor provides the familiar interface for manual intervention and tab-driven autocompletions, the Agent Manager functions as a "mission control" center for coordinating multiple agents operating asynchronously across disparate workspaces.2

The core innovation of Antigravity lies in its artifact-based workflow, which replaces traditional log-parsing with human-readable deliverables.3 These artifacts provide a transparent view of the agent's logic, allowing for iterative feedback through "Google Docs-style" commenting.4 The implementation plan is the most critical of these artifacts during the pre-execution phase, as it architects the technical approach, identifies the tech stack, and specifies the file changes required to accomplish a given task.4

| Artifact Component | Functional Purpose | Developer Interaction Model |
| :---- | :---- | :---- |
| Task List | Provides a structured sequence of work items and checkboxes. | Review for procedural completeness and step-level commenting. 4 |
| Implementation Plan | Details the technical architecture, technology stack, and file revisions. | Critical evaluation point for architectural approval before execution. 4 |
| Code Diffs | Illustrates exact line-by-line modifications proposed by the agent. | Acceptance, rejection, or request for specific revisions. 4 |
| Walkthrough | Summarizes changes and provides testing/verification instructions. | Final functional audit to confirm requirement satisfaction. 2 |
| Browser Recordings | Captures video evidence of the agent interacting with the UI. | Visual verification of functional web requirements without manual app execution. 4 |

The systemic reliability of this workflow depends on the agent's "Review Policy" and "Terminal Execution Policy".2 Developers can select between three primary modes: "Off" (never auto-execute), "Auto" (agent decides when to ask), and "Turbo" (always execute except on deny lists).9 For the implementation plan review process, the "Request Review" policy is standard, ensuring the agent always stops for human approval before transforming a plan into executable code.4

## **The Anatomy of an Antigravity Skill**

An Antigravity skill is a structured, encapsulated package of instructions, scripts, and resources that extends an agent's domain-specific capabilities.10 Unlike passive "rules" that govern every interaction in a workspace, skills are triggered dynamically through a "progressive disclosure" pattern.10 At the start of a session, the platform loads the metadata (name and description) of all available skills; once a task's intent matches a skill's description, the agent activates the full instructions contained within the SKILL.md file.10

The structure of a professional-grade skill is strictly defined, typically residing in either the project's .agent/skills/ directory or a global \~/.gemini/antigravity/skills/ path.10 This modularity ensures that specialized logic, such as the assessment of implementation plans, can be shared across teams or isolated to specific architectural domains.10

### **The SKILL.md Specification**

The SKILL.md file serves as the primary instruction set for the agent.10 It must begin with YAML frontmatter containing the skill's identifier and a third-person description.10 This description is the most critical field, as it functions as the "trigger phrase" that the Large Language Model (LLM) uses to recognize semantic relevance.10

| YAML Field | Requirement Status | Optimal Content Strategy |
| :---- | :---- | :---- |
| name | Recommended | Unique, lowercase, hyphenated identifier (e.g., plan-optimizer). 10 |
| description | Mandatory | Comprehensive summary in the third person, including specific keywords. 10 |
| goal | Recommended | A clear statement of the intended outcome of activating the skill. 12 |
| instructions | Recommended | Step-by-step logic, including specific prompting patterns like Chain-of-Thought. 10 |
| constraints | Recommended | Explicit "Do not" rules to prevent hallucination or unsafe actions. 16 |

Beyond the markdown instructions, a skill folder may contain several optional directories to enhance its depth.10 The scripts/ directory is used for "black box" executable logic, such as validation tools or schema checkers, which the agent can run to verify its own progress.10 The examples/ directory provides "few-shot" references that ground the agent's knowledge in real-world patterns, while the resources/ folder holds templates or supporting documentation.10

## **Engineering the Assessment Logic for Technical Plans**

A high-performance assessment skill must be built on the principles of systems engineering and rigorous project management. The assessment of an implementation plan is not merely a linguistic check; it is an architectural audit designed to ensure that the proposed solution is feasible, complete, and verifiable.7 To achieve this, the skill must implement a multi-layered review rubric that evaluates plans across several critical dimensions.20

### **The Rubric Framework for Implementation Plans**

Effective assessment requires a standardized rubric to translate qualitative architectural decisions into actionable feedback.20 The skill should instruct the agent to score every plan on a continuum from "Needs Improvement" to "Exemplary".20 This scoring mechanism ensures that the agent identifies specific weaknesses—such as a lack of dependency mapping or vague verification steps—before proceeding to the improvement phase.23

| Assessment Criterion | Hallmarks of Excellence | Indicators of Failure |
| :---- | :---- | :---- |
| Technical Traceability | Every proposed file change is linked to a specific functional requirement. 24 | Changes are proposed without clear reference to the initial task or spec. 4 |
| Procedural Granularity | Tasks are decomposed into atomic, manageable steps (e.g., "Least-to-Most"). 26 | Tasks are described as "Implement feature" without sub-task breakdowns. 7 |
| Dependency Mapping | Integration points and cross-cutting concerns are explicitly mapped. 23 | Unexpected side effects occur because system interdependencies were ignored. 23 |
| Verification Rigor | Each task includes a specific verification command (e.g., test or script). 4 | The plan lacks clear criteria for "done" or methods to prove correctness. 2 |
| Risk Assessment | Potential failure modes and edge cases are identified and mitigated. 19 | The plan assumes a "happy path" and fails to account for errors or timeouts. 6 |

To implement this assessment, the skill should utilize a "Chain-of-Thought" prompting pattern.27 The agent is instructed to first perform a "Surface Scan" of the directory tree, followed by an analysis of configuration metadata and entry points.7 Only after this initial research phase does it evaluate the specific technical approach against the project's "Constitution"—the non-negotiable principles defined in the workspace's memory.7

## **The Improvement Engine: Refining Steps and Requirements**

Once the assessment is complete, the skill must transition into the improvement phase. The goal of this phase is to transform an "adequate" implementation plan into a "rigorous" technical blueprint.7 This process involves the application of several advanced prompt engineering techniques, specifically designed to expand the depth and clarity of technical instructions.28

### **Task Decomposition and Least-to-Most Prompting**

The primary method for improving a plan's breakdown is task decomposition.26 The skill should instruct the agent to break "big fuzzy goals" into clear, small steps.28 This follows the "Least-to-Most" prompting approach, where the agent starts with foundational elements and builds complexity through progressive, interdependent steps.26 For example, a task like "Refactor the database schema" is improved by decomposing it into "Step 1: Create a backup of the current schema," "Step 2: Generate a migration file with the specific field changes," and "Step 3: Run the validation script to ensure no data loss".9

This decomposition ensures that the agent operates at a "higher, task-oriented level" while maintaining precision.3 If a task list is too long or touches multiple subsystems, the improvement logic should require the agent to perform an "Analysis Report" (similar to the /speckit.analyze phase), which reviews the tasks for risks or gaps before any code is written.7

### **SMART and MoSCoW Refinement**

To improve the definition of requirements, the skill should enforce the use of the SMART (Specific, Measurable, Achievable, Relevant, Time-bound) framework and the MoSCoW prioritization method.19 By tagging every work item with a priority level, the improved plan provides the developer with a clear understanding of the project's critical path.19

| Priority Level | Requirement Definition Strategy | Impact on the Breakdown |
| :---- | :---- | :---- |
| Must Have (M) | Essential, non-negotiable requirements for project success. 35 | Defined with the highest level of detail and verification. 35 |
| Should Have (S) | Important but not strictly mandatory for the current sprint. 35 | Included in the plan but marked as secondary to Must Haves. 35 |
| Could Have (C) | Desirable features that provide "nice-to-have" enhancements. 35 | Explicitly noted as "extra"; may be moved to the backlog if risks arise. 29 |
| Won't Have (W) | Items clearly out of scope for the current task. 36 | Documented in a "Non-Goals" section to prevent scope creep. 30 |

The refined requirements must be "Measurable," which in the Antigravity context means they are linked to a specific artifact or test result.4 For a web application, this might include a requirement that "The login page must load in under 2 seconds, as verified by the browser recording and performance logs".9

## **Integrating Spec-Driven Development (SDD)**

The most effective "review and improve" skills are those that ground the agent in a Spec-Driven Development (SDD) methodology.7 In this paradigm, the agent does not improvise; it follows a rigorous pipeline where every artifact is a standalone document that can be version-controlled and reviewed in Git.7 The SDD workflow provided by tools like spec-kit offers a blueprint for the skill's improvement logic.7

The improvement skill should mirror the following SDD phases to ensure architectural integrity 7:

1. **Specify**: The agent defines "What" to build in a technology-agnostic manner.  
2. **Clarify**: The agent identifies underspecified areas and asks targeted questions to the user.  
3. **Plan**: The agent designs "How" to build it, including technical approaches and data models.  
4. **Tasks**: The agent breaks the plan into ordered, actionable steps.  
5. **Analyze**: The agent reviews the tasks for risks, gaps, or missing edge cases.

By integrating these phases into the skill's SKILL.md instructions, the agent is forced to "work from the spec" rather than improvising code.7 This shift ensures that the payoff of using AI agents compounds over time, as every implemented change has documented context and a reviewable contract.7

### **The Role of Mathematical Verification**

In a technical assessment, qualitative judgments should be supplemented by quantitative metrics wherever possible. The skill should instruct the agent to use LaTeX for mathematical representation of plan quality or resource allocation.20 For example, a "Feasibility Score" () could be calculated based on the ratio of required tasks () to the available agent bandwidth () and the complexity factor ():

If , the skill should flag the plan as "High Risk" and suggest reducing the scope through MoSCoW prioritization.35 Similarly, the skill can evaluate the "Granularity Index" () of a task list by measuring the average steps () per requirement ():

A low  value indicates that the plan is underspecified and requires deeper decomposition before implementation.7

## **Security, Governance, and Human-in-the-Loop Controls**

The automation of technical planning introduces significant risks, including "Shadow AI," over-permissioned access, and the potential for data leakage.31 Therefore, the review and improvement skill must incorporate strict security and governance constraints.31 This follows a "Zero-Trust" architecture principle, which assumes that every proposed change—even if generated by an AI—must be authenticated and authorized through human oversight.25

### **Access Controls and Data Privacy**

The skill's instructions should enforce Role-Based Access Control (RBAC) and scoped entity-level context.31 The agent must not be given "full system access" by default; instead, it should be restricted to the specific documents and files required for the current task.31 Furthermore, the skill must include a "Safety" section that explicitly prohibits the use of internal or customer data for training external models.31

| Governance Dimension | Requirement for the Skill | Mechanism of Enforcement |
| :---- | :---- | :---- |
| Least-Privilege Access | Agent only sees documents relevant to the current plan. 31 | Manual scoped context or file-level "Allow lists." 1 |
| Human Approval | Critical changes require explicit "Proceed" actions. 8 | "Request Review" policy for the implementation plan artifact. 4 |
| Traceability | Every AI decision must be grounded in an explainable reasoning chain. 22 | Chain-of-Thought prompting in the SKILL.md body. 27 |
| Incident Response | Ability to disable AI features or roll back changes immediately. 25 | Inclusion of "rollback scripts" in the improved plan. 19 |

### **The "GhostClaw" and Malware Mitigation**

Recent security research highlights the risk of "browser session hijacking" and malicious installers targeting AI-assisted development.31 The improvement skill should incorporate a "Verification Plan" that specifically checks for these vulnerabilities.31 For instance, if an agent proposes installing a new dependency, the improved plan must require a "Security Audit" (e.g., npm audit or a specialized SAST tool) before the package is added to the codebase.31

## **Leveraging the Model Context Protocol (MCP)**

While skills provide the static instructions for task completion, the Model Context Protocol (MCP) acts as a universal "USB-C for AI," allowing agents to connect securely to real-time external data sources and tools.13 A professional review skill can be "supercharged" by integrating MCP servers to fetch current project data from Jira, Slack, or GitHub.13

The relationship between skills and MCP is complementary rather than competitive:

* **Skills**: Teach the agent "how" to use a tool according to the team's conventions (e.g., "Review this plan using our internal rubric").10  
* **MCP**: Provides the agent with the "abilities" or data required to execute those instructions (e.g., "Fetch the latest architecture standards from the company's internal GitHub repository").13

For example, a "hybrid" implementation of the plan-optimizer skill might use an MCP connector to query an internal database for a user's "debug info".15 When the user asks, "Why is this specific user getting a 500 error?", the agent doesn't just look at the code; it uses the MCP tool to fetch real data, identifies the malformed relationship, and then uses the skill's instructions to generate a rigorous improvement plan for the fix.15

## **Practical Workflow for the Plan Optimizer Skill**

To put the assessment and improvement logic into practice, the skill should follow a structured interaction loop within the Antigravity Agent Manager.4 This loop ensures that the agent remains a "collaborative team member" rather than an uncontrolled black box.2

### **Step 1: The Research Phase**

Before a plan is generated, the agent should initiate a research phase using the repo-research skill.6 This stage is "messy" and brainstorming-focused, often using separate "Sub-Agents" in disposable context to avoid polluting the main implementation thread.4 During this phase, the agent might use the Antigravity browser extension to capture the DOM of inspiration websites or to read documentation via the Stitch MCP server.6

### **Step 2: Drafting the Baseline Plan**

The agent produces the initial implementation plan and task list artifacts based on its research.4 At this point, the Review Policy is set to "Request Review," and the agent pauses.4

### **Step 3: Activation of the Optimizer Skill**

The user (or the agent itself, based on context) activates the plan-optimizer skill.10 The agent now reads the full SKILL.md instructions, including the rubric and refinement rules.10 It performs the "Constitution Check," flagging any critical architectural violations.7

### **Step 4: Iterative Refinement and Commenting**

The agent presents an "Improved Implementation Plan".4 The developer reviews this plan in the Antigravity Manager view, leaving comments on specific file changes or tech stack choices.8 These comments are "Google Docs-style," allowing for a non-linear, high-leverage review.4 Once the developer is satisfied, they click "Proceed".8

### **Step 5: Implementation and Verification**

The agent executes the refined tasks, checking them off in the task list artifact.4 As it completes each step, it generates code diffs and screenshots for verification.4 Finally, it produces a walkthrough that summarizes the changes and provides instructions for the user to run the final verification.2

## **Deployment and Lifecycle Management**

As agents scale within an organization, the management of skills becomes a critical operational task.39 Organizations face a "39% failure rate" in AI projects often due to a lack of governance and monitoring frameworks.22 To prevent this, the deployment of the plan-optimizer skill must follow a "gradual rollout" strategy, using feature flags to limit exposure to specific teams before organization-wide adoption.22

| Lifecycle Phase | Critical Activity | Measurement Metric |
| :---- | :---- | :---- |
| Design & Testing | Pilot the rubric with sample work to ensure it differentiates performance. 20 | Inter-rater reliability (Consistency between different reviewers). 20 |
| Phased Rollout | Deploy the skill to a "Beta" workspace or a specific department (e.g., Backend). 31 | Task success rate and reduction in "correction loops." 6 |
| Full Deployment | Enable the skill globally (\~/.gemini/antigravity/skills/) for all projects. 10 | Organizational ROI and "Bus Factor" reduction metrics. 15 |
| Continuous Tuning | Retrain the agent's logic based on production logs and user feedback. 22 | Correctness and relevance of AI-generated refinements. 22 |

Managing the lifecycle also involves "Skill Hygiene".41 Because Antigravity loads metadata for every installed skill, an overabundance of skills can degrade performance and lead to "irrelevant auto-activation".41 Teams should "Install Strategically," using bundles (e.g., security-core or architecture-review) to group related skills for targeted installation.41

## **Case Study: Optimizing a Fintech Dashboard Plan**

To illustrate the impact of the refinement skill, consider the implementation of a "Personal Finance Risk Dashboard".1 A baseline agent might propose a simple plan: "Build a Next.js app with Tailwind and Shadcn/ui that shows different risk profiles for Savings, Bonds, and Crypto".1

The plan-optimizer skill would intervene to improve this breakdown:

* **Assessment**: The skill identifies that the plan lacks a verification strategy for the "Crypto" page's real-time volatility data and has no dependency mapping for the "Index Funds" slider functionality.1  
* **Refinement**: The improved plan decomposes the "Build" step into:  
  1. **Backend Logic**: Design the database schema for the four risk profiles ().1  
  2. **UI Scaffolding**: Use npx \-y create-next-app to initialize the project in the current directory.42  
  3. **Component Library**: Set up the shadcn/ui components specifically for the sliders and dark mode animations.1  
  4. **Verification**: Conduct a "Browser Recording" session to verify that the time horizon slider correctly updates the projected returns.4

The result is a "standardized manifest" of work that feels like a "senior designer reviewed them".16 This transformation from "average" AI output to "production-grade" engineering is the direct result of the assessment and improvement logic embedded in the skill.50

## **Future Directions: From Prompting to Teaching**

The transition from "prompt engineering" to "agent teaching" is the next frontier of software development.15 Platforms like Antigravity allow developers to "hard-code proprietary logic" directly into the IDE, effectively transforming the AI into a specialized employee who understands the unique nuances of their tech stack.15

Every skill created—including the plan-optimizer—becomes a part of the organization's "personal AI memory".49 Over time, the agent doesn't just store instructions; it understands the intent, brand voice, and reasoning chain of the user.49 This "Vibe Coding" loop, combined with the rigorous safety of the artifact system, ensures that the AI evolves alongside the team's workflow.5

The impact on technical debt is profound. By encoding architecture reviews as Skills, the "Bus Factor" is significantly reduced; when a new developer clones the repository, the AI already "knows" how to interact with the system because the review logic is part of the version-controlled codebase.7 In the era of agents, the implementation plan is no longer a static document; it is a dynamic, optimized blueprint for autonomous software creation.3

## **Strategic Conclusions**

The engineering of an Antigravity skill for implementation plan review represents the pinnacle of current agentic orchestration. By moving the point of human leverage from the "code generation" phase to the "architectural planning" phase, developers can ensure that autonomous systems operate within the bounds of safety, feasibility, and technical excellence.

The "Review and Improve" skill functions as an automated quality gate that prevents the proliferation of technical debt and ensures that every AI-generated task list is verifiable and grounded in established project requirements. As organizations scale their use of agents across global workspaces, the standardization of these review patterns through the SKILL.md format will be the differentiator between chaotic, disconnected experiments and robust, scalable AI integration.

The future of software development lies in the "Human-in-the-Loop" model, where the agent acts as the tireless implementer while the human remains the definitive architect. Through the systematic assessment and refinement of implementation plans, this partnership can reach a state of high-fidelity productivity, enabling the rapid delivery of complex, secure, and mission-critical software.

#### **Works cited**

1. Google Antigravity Tutorial: Build a Finance Risk Dashboard \- DataCamp, accessed March 20, 2026, [https://www.datacamp.com/de/tutorial/google-antigravity-tutorial](https://www.datacamp.com/de/tutorial/google-antigravity-tutorial)  
2. Google Antigravity: How AI-Assisted Coding Works | SDH Global, accessed March 20, 2026, [https://sdh.global/blog/ai-ml/how-google-antigravity-makes-ai-assisted-coding-actually-work-for-developers/](https://sdh.global/blog/ai-ml/how-google-antigravity-makes-ai-assisted-coding-actually-work-for-developers/)  
3. Build with Google Antigravity, our new agentic development platform, accessed March 20, 2026, [https://developers.googleblog.com/build-with-google-antigravity-our-new-agentic-development-platform/](https://developers.googleblog.com/build-with-google-antigravity-our-new-agentic-development-platform/)  
4. Getting Started with Google Antigravity, accessed March 20, 2026, [https://codelabs.developers.google.com/getting-started-google-antigravity](https://codelabs.developers.google.com/getting-started-google-antigravity)  
5. Google Antigravity is an 'agent-first' coding tool \- Altamira, accessed March 20, 2026, [https://www.altamira.ai/blog/antigravity-is-agent-first-coding-tool/](https://www.altamira.ai/blog/antigravity-is-agent-first-coding-tool/)  
6. Advanced context engineering guide for vibe coding | antigravity \- Wandb, accessed March 20, 2026, [https://wandb.ai/ai-team-articles/antigravity/reports/Advanced-context-engineering-guide-for-vibe-coding--VmlldzoxNTc3MTMxMg](https://wandb.ai/ai-team-articles/antigravity/reports/Advanced-context-engineering-guide-for-vibe-coding--VmlldzoxNTc3MTMxMg)  
7. Spec-Driven ADK Agent Development with Antigravity and Spec-kit, accessed March 20, 2026, [https://codelabs.developers.google.com/sdd-adk-antigravity](https://codelabs.developers.google.com/sdd-adk-antigravity)  
8. Implementation Plan \- Google Antigravity Documentation, accessed March 20, 2026, [https://antigravity.google/docs/implementation-plan](https://antigravity.google/docs/implementation-plan)  
9. Tutorial : Getting Started with Google Antigravity | by Romin Irani \- Medium, accessed March 20, 2026, [https://medium.com/google-cloud/tutorial-getting-started-with-google-antigravity-b5cc74c103c2](https://medium.com/google-cloud/tutorial-getting-started-with-google-antigravity-b5cc74c103c2)  
10. Agent Skills \- Google Antigravity Documentation, accessed March 20, 2026, [https://antigravity.google/docs/skills](https://antigravity.google/docs/skills)  
11. Creating an ADK Agent Skill in Antigravity | by Giovanni Galloro | Google Cloud \- Medium, accessed March 20, 2026, [https://medium.com/google-cloud/creating-an-adk-agent-skill-in-antigravity-0031f5f82ccb](https://medium.com/google-cloud/creating-an-adk-agent-skill-in-antigravity-0031f5f82ccb)  
12. Tutorial : Getting Started with Google Antigravity Skills, accessed March 20, 2026, [https://medium.com/google-cloud/tutorial-getting-started-with-antigravity-skills-864041811e0d](https://medium.com/google-cloud/tutorial-getting-started-with-antigravity-skills-864041811e0d)  
13. Claude Skills vs. MCP: A Technical Comparison for AI Workflows | IntuitionLabs, accessed March 20, 2026, [https://intuitionlabs.ai/articles/claude-skills-vs-mcp](https://intuitionlabs.ai/articles/claude-skills-vs-mcp)  
14. antigravity-skills/README.md at main \- GitHub, accessed March 20, 2026, [https://github.com/guanyang/antigravity-skills/blob/main/README.md](https://github.com/guanyang/antigravity-skills/blob/main/README.md)  
15. Google Antigravity vs. Claude MCP: IDE Integration & Vibe Coding | VERTU, accessed March 20, 2026, [https://vertu.com/lifestyle/google-antigravity-skills-vs-claude-which-ai-framework-dominates-the-2026-developer-workflow/](https://vertu.com/lifestyle/google-antigravity-skills-vs-claude-which-ai-framework-dominates-the-2026-developer-workflow/)  
16. antigravity-skill-creator \- LobeHub, accessed March 20, 2026, [https://lobehub.com/bg/skills/ccacheroc-gaia-template-antigravity-skill-creator](https://lobehub.com/bg/skills/ccacheroc-gaia-template-antigravity-skill-creator)  
17. Authoring Google Antigravity Skills, accessed March 20, 2026, [https://codelabs.developers.google.com/getting-started-with-antigravity-skills](https://codelabs.developers.google.com/getting-started-with-antigravity-skills)  
18. Technical Assessment \- Defense Acquisition University, accessed March 20, 2026, [https://content1.dau.edu/DAUMIG\_se-brainbook\_189/content/Management%20Processes/Technical-Assessment.html](https://content1.dau.edu/DAUMIG_se-brainbook_189/content/Management%20Processes/Technical-Assessment.html)  
19. Project Management Guide for Beginners & Pros in 2026 \- Celoxis®, accessed March 20, 2026, [https://www.celoxis.com/article/project-management-guide](https://www.celoxis.com/article/project-management-guide)  
20. Rubric Best Practices, Examples, and Templates \- Teaching Resources, accessed March 20, 2026, [https://teaching-resources.delta.ncsu.edu/rubric\_best-practices-examples-templates/](https://teaching-resources.delta.ncsu.edu/rubric_best-practices-examples-templates/)  
21. Using AI to Create Rubrics \- HumTech \- UCLA, accessed March 20, 2026, [https://humtech.ucla.edu/instructional-support/ai-toolkit-for-the-humanities-classroom/using-ai-to-create-rubrics/](https://humtech.ucla.edu/instructional-support/ai-toolkit-for-the-humanities-classroom/using-ai-to-create-rubrics/)  
22. The Ultimate Checklist for Rapidly Deploying AI Agents in Production, accessed March 20, 2026, [https://www.getmaxim.ai/articles/the-ultimate-checklist-for-rapidly-deploying-ai-agents-in-production/](https://www.getmaxim.ai/articles/the-ultimate-checklist-for-rapidly-deploying-ai-agents-in-production/)  
23. Impact analysis explained: what it is, types, steps & tools (2027 guide), accessed March 20, 2026, [https://monday.com/blog/project-management/impact-analysis/](https://monday.com/blog/project-management/impact-analysis/)  
24. Why Requirements Model Assessment Fails \- Agility at Scale, accessed March 20, 2026, [https://agility-at-scale.com/safe/requirements-model/why-requirements-model-assessment-fails/](https://agility-at-scale.com/safe/requirements-model/why-requirements-model-assessment-fails/)  
25. Enterprise architecture (EA) risk management: Best practices \- Diligent, accessed March 20, 2026, [https://www.diligent.com/resources/blog/enterprise-architecture-risk-management](https://www.diligent.com/resources/blog/enterprise-architecture-risk-management)  
26. Advanced AI Prompt Engineering Techniques for Marketing & Business | Anicca Digital, accessed March 20, 2026, [https://anicca.co.uk/blog/advanced-ai-prompt-engineering-techniques-for-marketing-business/](https://anicca.co.uk/blog/advanced-ai-prompt-engineering-techniques-for-marketing-business/)  
27. Mastering Prompt Engineering (Complete 2026 Guide) | By Ivan Escribano | Medium, accessed March 20, 2026, [https://medium.com/@ivanescribano1998/mastering-prompt-engineering-complete-2026-guide-a639b42120e9](https://medium.com/@ivanescribano1998/mastering-prompt-engineering-complete-2026-guide-a639b42120e9)  
28. The Evolution of Prompt Engineering: A Complete Guide \- Towards AI, accessed March 20, 2026, [https://pub.towardsai.net/the-evolution-of-prompt-engineering-a-complete-guide-992c6111d97a](https://pub.towardsai.net/the-evolution-of-prompt-engineering-a-complete-guide-992c6111d97a)  
29. MoSCoW Prioritization: How to Use It in Product Management \- Product School, accessed March 20, 2026, [https://productschool.com/blog/product-strategy/moscow-prioritization](https://productschool.com/blog/product-strategy/moscow-prioritization)  
30. Project implementation plan: What to include and 5 essential steps \- Teamwork.com, accessed March 20, 2026, [https://www.teamwork.com/blog/implementing-a-project-plan/](https://www.teamwork.com/blog/implementing-a-project-plan/)  
31. AI Agent Safety Checklist | eSecurity Planet, accessed March 20, 2026, [https://www.esecurityplanet.com/artificial-intelligence/ai-agent-safety-checklist/](https://www.esecurityplanet.com/artificial-intelligence/ai-agent-safety-checklist/)  
32. Prompt Engineering 101 | 10 Proven Techniques to Get 10x Better AI Results, accessed March 20, 2026, [https://www.promptitude.io/post/prompt-engineering-101-10-proven-techniques-to-get-10x-better-ai-results](https://www.promptitude.io/post/prompt-engineering-101-10-proven-techniques-to-get-10x-better-ai-results)  
33. Mastering Prompt Engineering: The Key to Unlocking Gen AI's Full Potential \- CuriousCore, accessed March 20, 2026, [https://curiouscore.com/resource/mastering-prompt-engineering-the-key-to-unlocking-gen-ais-full-potential/](https://curiouscore.com/resource/mastering-prompt-engineering-the-key-to-unlocking-gen-ais-full-potential/)  
34. Simple MoSCoW Prioritization Guide for SMBs \- Pipedrive, accessed March 20, 2026, [https://www.pipedrive.com/en/blog/moscow-prioritization](https://www.pipedrive.com/en/blog/moscow-prioritization)  
35. What is MoSCoW Prioritization Method & How to Use it? \- Agilemania, accessed March 20, 2026, [https://agilemania.com/moscow-prioritization-method](https://agilemania.com/moscow-prioritization-method)  
36. MoSCoW Prioritization Made Simple: The Ultimate Agile Guide \- Talent500, accessed March 20, 2026, [https://talent500.com/blog/moscow-prioritization-a-step-by-step-guide/](https://talent500.com/blog/moscow-prioritization-a-step-by-step-guide/)  
37. Using the MoSCoW Method to Prioritize Projects \- ProjectManager, accessed March 20, 2026, [https://www.projectmanager.com/training/prioritize-moscow-technique](https://www.projectmanager.com/training/prioritize-moscow-technique)  
38. ERP Implementation Best Practices and Pitfalls to Avoid \- SAP, accessed March 20, 2026, [https://www.sap.com/resources/erp-implementation-best-practices](https://www.sap.com/resources/erp-implementation-best-practices)  
39. AI Agent Readiness Checklist \- AvePoint, accessed March 20, 2026, [https://www.avepoint.com/ebooks/ai-agent-readiness-checklist](https://www.avepoint.com/ebooks/ai-agent-readiness-checklist)  
40. AI Readiness Checklist: Simple 9-Step Guide (2025) \- RTS Labs, accessed March 20, 2026, [https://rtslabs.com/ai-readiness-checklist/](https://rtslabs.com/ai-readiness-checklist/)  
41. rmyndharis/antigravity-skills: A curated collection of Agent ... \- GitHub, accessed March 20, 2026, [https://github.com/rmyndharis/antigravity-skills](https://github.com/rmyndharis/antigravity-skills)  
42. awesome-system-prompts/leaks/gemini/archived/2025-11-18\_prompt\_antigravity-planinng.md at main \- GitHub, accessed March 20, 2026, [https://github.com/EliFuzz/awesome-system-prompts/blob/main/leaks/gemini/archived/2025-11-18\_prompt\_antigravity-planinng.md](https://github.com/EliFuzz/awesome-system-prompts/blob/main/leaks/gemini/archived/2025-11-18_prompt_antigravity-planinng.md)  
43. I Tried 20+ MCP (Model Context Protocol) Courses on Udemy: Here are My Top 5 Recommendations for…, accessed March 20, 2026, [https://medium.com/javarevisited/i-tried-20-mcp-model-context-protocol-courses-on-udemy-here-are-my-top-5-recommendations-for-921440120326](https://medium.com/javarevisited/i-tried-20-mcp-model-context-protocol-courses-on-udemy-here-are-my-top-5-recommendations-for-921440120326)  
44. Is anyone building an AI agent using Claude Skills and MCP together? \- Reddit, accessed March 20, 2026, [https://www.reddit.com/r/mcp/comments/1rsnrbw/is\_anyone\_building\_an\_ai\_agent\_using\_claude/](https://www.reddit.com/r/mcp/comments/1rsnrbw/is_anyone_building_an_ai_agent_using_claude/)  
45. Review of Google Antigravity for Building Jira Apps \- Work Life by Atlassian, accessed March 20, 2026, [https://www.atlassian.com/blog/developer/review-of-google-antigravity-for-building-jira-apps](https://www.atlassian.com/blog/developer/review-of-google-antigravity-for-building-jira-apps)  
46. Commands vs MCP vs Skills (What I Use), accessed March 20, 2026, [https://www.youtube.com/watch?v=xAIN7YHXfCY](https://www.youtube.com/watch?v=xAIN7YHXfCY)  
47. Learn How AI Agents Are Changing Software Development by Building a Flutter App Using Antigravity and Stitch \- freeCodeCamp, accessed March 20, 2026, [https://www.freecodecamp.org/news/learn-how-ai-agents-are-changing-development-by-building-a-flutter-app/](https://www.freecodecamp.org/news/learn-how-ai-agents-are-changing-development-by-building-a-flutter-app/)  
48. AI readiness assessment: How to evaluate your processes, data, systems, and culture, accessed March 20, 2026, [https://lucid.co/blog/ai-readiness-assessment-checklist](https://lucid.co/blog/ai-readiness-assessment-checklist)  
49. How Google AntiGravity Skill Builder Lets You Clone Your Work Habits Into AI \- Reddit, accessed March 20, 2026, [https://www.reddit.com/r/AISEOInsider/comments/1qkz24p/how\_google\_antigravity\_skill\_builder\_lets\_you/](https://www.reddit.com/r/AISEOInsider/comments/1qkz24p/how_google_antigravity_skill_builder_lets_you/)  
50. 10 Must-Have Skills for Claude (and Any Coding Agent) in 2026 \- Medium, accessed March 20, 2026, [https://medium.com/@unicodeveloper/10-must-have-skills-for-claude-and-any-coding-agent-in-2026-b5451b013051](https://medium.com/@unicodeveloper/10-must-have-skills-for-claude-and-any-coding-agent-in-2026-b5451b013051)