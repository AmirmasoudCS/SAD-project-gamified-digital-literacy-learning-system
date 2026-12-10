# Domain Modeling – Team Decisions and Questions

This document records the decisions required to finalize the domain model of the Digital Literacy Learning System.

For each question:
- Review the explanation and the relevant modeling decision.
- Consider the suggested option.
- Discuss it with the team if necessary.
- Record the final decision under `Answer:`.

---

# Part A – Finalizing the Domain Classes

### Q1: Should `User` and `Role` be modeled as two separate classes?

A user may have more than one role in the system. For example, the same person might be both a Teacher and a Learner.

**Suggestion:** Model `User` and `Role` as separate classes with a many-to-many association. Do not model Learner, Teacher, and System Administrator as subclasses of User, because a user can hold multiple roles.

**Answer:** Model them as separate classes.

---

### Q2: Should `LearningUnit` be retained as an independent class?

A LearningUnit contains educational content such as a learning objective, explanation, example, key points, and related missions.

**Suggestion:** Keep `LearningUnit` as a class because it is an independently identifiable educational entity with its own content and relationships.

**Answer:** Keep `LearningUnit` as a class.

---

### Q3: Should `Mission` and `MissionVersion` be modeled as separate classes?

The SRS requires the system to preserve published mission versions so that historical attempts remain associated with the version that was available when the attempt was made.

**Suggestion:** Keep both classes:
- `Mission` represents the logical mission.
- `MissionVersion` represents a particular published version of that mission.

This separation allows the system to update missions without changing the historical context of previous attempts.

**Answer:**Keep both classes (`Mission` and `MissionVersion`) with an aggregation relationship between them since `MissionVersion` can not exist without `Mission`.

---

### Q4: Should `MissionActivity` be retained as a separate class?

A mission can contain one or more activities. Activities may have different interaction types, such as multiple-choice questions, action selection, identifying suspicious signs, or simulated configuration.

**Suggestion:** Keep `MissionActivity` as a class because each activity has its own type, content, acceptable answer or state, success criteria, and feedback.

**Answer:**Keep it as a separate class with an aggregation relationship so in case of `Mission` deletion, the `MissionActivity` should also be deleted.

---

### Q5: Should `AnswerOption` be an independent class?

Some activities provide multiple answer options, while others may involve selecting an action or configuring a simulated environment.

**Suggestion:** Keep `AnswerOption` as a class if answer options have their own descriptions, values, or relationships with activities. Otherwise, they could be modeled as part of the activity's content. We should avoid forcing every activity type to use answer options.

**Answer:**Don't make it as a separate class, since we can have multiple answeres modeled as a single option in the question options (example: A:... B:... C:... D: A & C).

---

### Q6: Should `SuccessCriterion` be a separate class or an attribute of `MissionActivity`?

Each activity has a success criterion that determines whether the learner's response or configured state is acceptable.

**Suggestion:** Model `SuccessCriterion` as a separate class if an activity can have multiple criteria or if criteria have their own descriptions and evaluation details. Otherwise, it can be represented as an attribute of `MissionActivity`.

**Answer:**Keep it as an attribute of `MissionActivity` and not make the diagram not complex and simple.

---

### Q7: Should `Feedback` be retained as a separate class?

The system provides feedback based on the learner's selected answer or configured state.

**Suggestion:** Keep `Feedback` as a separate class if different feedback messages can be associated with different answers, outcomes, or criteria. If feedback is simply one text field per activity, it may be an attribute instead.

**Answer:**Since we want to have different `Feedback` based on different answeres then we need to have it as a separate class.

---

### Q8: Should both `LearningPath` and `LearningStage` be modeled as separate classes?

A LearningPath organizes educational content into stages. Stages can have prerequisites and availability or completion statuses.

**Suggestion:** Keep both classes:
- `LearningPath` represents the overall learning sequence.
- `LearningStage` represents an individual stage within that path.

**Answer:**Keep them as two separate classes since each `LearningStage` can have their own attributes.

---

### Q9: Should `MissionAttempt` be modeled as an independent event class?

The system records each learner's mission attempt, including the submission time, attempt number, submitted answer, result, and hints used.

**Suggestion:** Keep `MissionAttempt` as a class. It represents an event connecting a learner to a particular mission version and preserves the history of the learner's attempts.

**Answer:**Keep it as a separate class since we need to record the historical data of each user.

---

### Q10: Should `RemedialActivity` and `RemedialRule` be separate classes?

The system provides remedial activities when learners make certain errors or fail to demonstrate particular skills. Rules determine when remedial activities are triggered and how learners return to the learning path.

**Suggestion:** Keep both classes:
- `RemedialActivity` represents the educational activity used to address a learning difficulty.
- `RemedialRule` represents the conditions and logic that determine when the activity is recommended or assigned.

**Answer:**Keep them as two separate classes.

---

### Q11: Should `Skill` be modeled as an independent class?

The system tracks skills demonstrated by learners and uses them in remedial recommendations and badge-related conditions.

**Suggestion:** Keep `Skill` as a class if skills are independently identifiable concepts that can be associated with multiple missions, learners, remedial activities, or badges.

**Answer:**Keep it as a separate class since we need to associate it with multiple things in our system.

---

### Q12: Should both `Badge` and `RewardAllocation` be modeled as separate classes?

The system awards points and skill badges based on learner achievements. It must also prevent duplicate badge allocation and unlimited point generation through repeated attempts.

**Suggestion:** Keep both classes:
- `Badge` represents the reward or achievement definition.
- `RewardAllocation` records the event in which a reward is granted to a learner.

This separation helps preserve reward history and prevent duplicate allocations.

**Answer:**Keep them as two separate classes since we need a method to track the allocation of the rewards and badges of missions, badges, and maybe event.

---

### Q13: How should `LearningProgress` be modeled?

The system maintains learner progress, including stage completion and learning outcomes. Progress can potentially be calculated from mission attempts and other learning records.

**Options:**
- A. Model `LearningProgress` as an independent class that stores the learner's current progress.
- B. Do not create a separate class; derive progress whenever it is needed from attempts and other records.
- C. Store current progress separately while retaining attempts and other records as historical evidence.

**Suggestion:** Option C. It allows the system to maintain progress efficiently while preserving the underlying records used to calculate or verify it.

**Answer:**Option C since it is the best of two other methods.

---

### Q14: Should `LearningTopic` be an independent class or an attribute?

The SRS limits the system to three learning topics:
- Account Protection
- Privacy
- Suspicious Messages and Information

**Options:**
- A. Model `LearningTopic` as a separate class.
- B. Represent the topic as a fixed-value attribute of another class, such as `LearningUnit` or `Mission`.

**Suggestion:** Option A if topics have their own relationships or need to be independently managed. Otherwise, Option B is simpler and may be sufficient for the current project scope.

**Answer:**Option A since we might need to manage the topics independently and might need to develop the system further with more topics. So it keeps the system maintainable.

---

### Q15: Should `ErrorCategory` be modeled as an independent class?

Remedial rules may be triggered by specific categories of learner errors.

**Suggestion:** Model `ErrorCategory` as a separate class if error categories are independently defined and reused by multiple rules or remedial activities. Otherwise, they can be represented as fixed values or attributes.

**Answer:**Keep it as a separate class since we might need to throw different errors based on a mistake that the user made. (for example, ran out of time, multiple choices selected, or wrong answer).

---

# Part B – Attributes and Their Ownership

### Q16: Which attributes should belong to `User`?

Potential attributes include:
- `userId`
- `name`
- `email`
- `passwordHash`
- `accountStatus`

The user's role should be represented through the association with `Role`, rather than duplicated as a User attribute.

**Suggestion:** Include the listed attributes where they are supported by the SRS or necessary for the system's account management requirements. Use `userId` as the identifier.

**Answer:**Keep them in the `User`.

---

### Q17: How should attributes be divided between `Mission` and `MissionVersion`?

A mission may be updated over time, but historical attempts must remain associated with the published version used during those attempts.

Potential attributes include:

For `Mission`:
- `missionId`
- `title`
- `description`
- `topic`

For `MissionVersion`:
- `versionId`
- `versionNumber`
- `scenario`
- `publicationDate`
- `versionStatus`

**Suggestion:** Keep stable mission identity and general information in `Mission`. Put version-specific content and publication information in `MissionVersion` so that historical versions remain distinguishable.

**Answer:**First of all we need some identifier to specify which version of the mission we currently have in our system, so it seems it is a good idea to have `versionId` also in the `Mission`. and also it seems that it is a better option to have `description` and `topic` in `MissionVersion` since we might need to edit a tpyo or update a sentence in a description, if we have them under `Mission` it might not be editable for the teacher and they need to delete the `Mission` to have the edit applied.

---

### Q18: Which attributes should belong to `MissionAttempt`?

Potential attributes include:
- `attemptId`
- `attemptNumber`
- `submittedAnswer`
- `result`
- `submissionTime`
- `hintsUsed`
- `score`

The SRS explicitly mentions recording the attempt number, submitted answer, result, submission time, and hints used.

**Suggestion:** Include the explicitly required attributes. Include `score` only if the team decides that an individual mission attempt needs a separately recorded score. Do not assume that educational success and gamification points are the same thing.

**Answer:**Have all of them.

---

### Q19: Which attributes should belong to `LearningProgress`?

Potential attributes include:
- `progressId`
- `completionStatus`
- `achievedSkills`
- `lastUpdated`
- `completionPercentage`

Some of these values may be derived from mission attempts, completed stages, or demonstrated skills.

**Suggestion:** Include only attributes that represent information the system needs to maintain independently. Values that can reliably be calculated from other records do not necessarily need to be stored as attributes.

Should completion percentage be stored or calculated when needed?

**Answer:**Since we decided to have it not as a separate class, so we don't need to have these attributes for it. The attributes (if needed) can be attributes of a more general class.

---

### Q20: Which attributes should belong to `RewardAllocation`?

Potential attributes include:
- `allocationId`
- `allocationDate`
- `rewardType`
- `pointsAwarded`
- `allocationReason`

The system must record reward allocation events and prevent duplicate rewards.

**Suggestion:** Keep attributes that describe when, why, and to whom a reward was granted. Avoid duplicating reward definitions that should belong to `Badge` or another reward-related class.

**Answer:**Keep all of the above, but we need to decide how would `pointsAwarded` be represented, since we might have `rewardType=Badge` and then since it doesn't have ponts so it should be Nullable attribute.

---

### Q21: Which attributes should belong to `LearningUnit`?

Potential attributes include:
- `learningUnitId`
- `title`
- `learningObjective`
- `explanation`
- `example`
- `keyPoints`

The SRS identifies these as components of learning-unit content.

**Suggestion:** Include these attributes in `LearningUnit`. If content needs to support multiple media types or independently managed content sections, discuss whether additional classes are necessary. Do not introduce such classes without a requirement.

**Answer:** Since SRS mentions to contain all of them, so we need all of them.

---

### Q22: Should attributes include data types and identifiers in the domain class diagram?

For example:
- `userId: Integer`
- `name: String`
- `submissionTime: DateTime`

**Suggestion:** Include meaningful identifiers and basic data types if they improve clarity. Avoid database-specific implementation details, such as SQL column types, indexes, or storage definitions, because this is a domain model rather than a database schema.

**Answer:**Lets have them included.

---

# Part C – Relationships and Multiplicities

### Q23: What should the relationships between `User`, `Role`, `Teacher`, and `LearningUnit` be?

The system has three roles: Learner, Teacher, and System Administrator. A user may hold more than one role. Teachers are responsible for managing educational content.

**Suggestion:**
- A User can have one or more Roles.
- A Role can be assigned to multiple Users.
- A Teacher can create or manage multiple LearningUnits.
- Each LearningUnit should have an identifiable responsible Teacher if required by the system.

The role association should be modeled through `User` and `Role`, not through inheritance.

**Answer:** Keep the suggestions.

---

### Q24: What should the relationships between `LearningUnit`, `Mission`, `MissionVersion`, and `MissionActivity` be?

The SRS describes learning units as having related missions. Missions contain activities, and published mission versions must be preserved.

**Suggestion:**
- A LearningUnit can be associated with multiple Missions.
- Each Mission belongs to one or more LearningUnits only if the requirements support shared missions; otherwise, use one LearningUnit per Mission.
- A Mission can have multiple MissionVersions.
- Each MissionVersion belongs to exactly one Mission.
- A MissionVersion contains one or more MissionActivities.
- Each MissionActivity belongs to one MissionVersion.

**Answer:**Keep the suggested.

---

### Q25: What should the relationships between `MissionActivity`, `AnswerOption`, `SuccessCriterion`, and `Feedback` be?

Activities may provide answer options, have success criteria, and produce feedback based on the learner's response or configured state.

**Suggestion:**
- A MissionActivity may have zero or more AnswerOptions, depending on its activity type.
- A MissionActivity should have one or more SuccessCriteria if criteria are modeled as a separate class.
- A MissionActivity may have multiple Feedback entries if feedback is modeled independently.
- Feedback should be associated with the relevant answer, outcome, or criterion when necessary.

An important consideration: simulated configuration activities may evaluate an acceptable state without using multiple-choice AnswerOptions.

**Answer:**Since we decided to have `AnswerOption` and `SuccessCriterion` as attributes and not separate classes we need not to determine their relationships. But the relationship between `Feedback` and `MissionActivity` seems to be better represented as many-to-many.

---

### Q26: What should the relationships between `LearningPath` and `LearningStage` be?

A LearningPath organizes stages. Stages may have prerequisites and may contain or reference learning units and missions.

**Suggestion:**
- A LearningPath contains one or more LearningStages.
- Each LearningStage belongs to exactly one LearningPath.
- A LearningStage may have zero or more prerequisite stages.
- A LearningStage may reference one or more LearningUnits or Missions, depending on the intended organization.

Should a learner be associated with only one LearningPath or be able to follow multiple LearningPaths?

**Answer:**Keep the suggestions.

---

### Q27: What should the relationships involving `MissionAttempt` be?

A learner can attempt missions multiple times. Each attempt must preserve the mission version used during that attempt.

**Suggestion:**
- One Learner can have multiple MissionAttempts.
- Each MissionAttempt belongs to exactly one Learner.
- Each MissionAttempt references exactly one MissionVersion.
- A MissionVersion can have multiple MissionAttempts.

One additional decision is necessary: should a submitted answer be stored as one answer for the entire mission, or should the system record individual submissions for each activity?

The SRS describes activities within missions, so activity-level submission records may be necessary if the system evaluates each activity independently.

**Answer:**Keep the suggestions and also keep a activity-level history since the SRS requires it.

---

### Q28: What should the relationships between `RemedialRule`, `RemedialActivity`, `Skill`, and `ErrorCategory` be?

Remedial rules determine when a learner should receive remedial activities based on learning difficulties, errors, or missing skills.

**Suggestion:**
- A RemedialRule can reference one or more RemedialActivities.
- A RemedialActivity may address one or more Skills.
- A Skill may be associated with multiple RemedialActivities.
- An ErrorCategory may be associated with multiple RemedialRules.
- A RemedialRule should define the trigger condition, return path, and reevaluation criterion.

Should a RemedialRule reference both Skill and ErrorCategory, or should it use only one of them?

**Answer:**Lets keep the suggestions and also have RemedialRule reference both `Skill` and `ErrorCategory`.

---

### Q29: What should the relationships between `Skill`, `Badge`, `RewardAllocation`, and `User` be?

The system tracks demonstrated skills, awards badges, and allocates points or other rewards.

**Suggestion:**
- A Mission or MissionActivity can be associated with one or more Skills.
- A Learner can demonstrate multiple Skills.
- A Badge can represent achievement of one or more Skills.
- A Learner can receive multiple Badges.
- A RewardAllocation belongs to one Learner.
- A RewardAllocation should reference the reward being granted.

Should points be modeled as a separate Reward class, or should point allocation simply be recorded through `RewardAllocation`?

**Answer:**Keep the suggestions and also have points recorded through `RewardAllocation`.

---

# Part D – Final Modeling Decisions and Scope

### Q30: Do we agree on the following modeling and scope constraints?

The domain model should represent the requirements described in the SRS without introducing unnecessary or out-of-scope concepts.

Please confirm the following:

1. The system covers only three learning topics:
   - Account Protection
   - Privacy
   - Suspicious Messages and Information

2. The system uses hypothetical scenarios only.

3. The system does not modify real accounts or devices.

4. Free-form AI-based evaluation is outside the project scope.

5. Payments, marketplaces, chat, competition, and social integrations are excluded.

6. Historical mission versions must be preserved for previous attempts.

7. Access to learner records must be restricted according to user roles.

8. `Hint` should not be modeled as a separate class unless the team identifies a specific requirement that justifies it. The number of hints used can be an attribute of `MissionAttempt`.

9. Stage prerequisites should initially be modeled as relationships between `LearningStage` instances, not as a separate class.

10. Technical implementation concepts such as Database, API, Controller, Screen, Service, and Repository should not appear in the domain class diagram.

11. The domain model should contain domain classes, attributes, relationships, and multiplicities, but no operations or methods.

**Suggestion:** Follow these constraints unless the team identifies a specific SRS requirement that justifies a different decision.

**Answer:** 8. About `Hint` we think it is better to model it as a separate class since each `MissionActivity` might have multiple hints for itself.

---

# Part E – Report Preparation and Team Contributions

### Q31: Have we prepared the brainstorming evidence required by the Phase 1 guide?

The guide expects the team to identify and extract relevant domain information from the source material.

This may include:
- Highlighted sections of the SRS.
- Extracted phrases and their source locations.
- Identification of nouns, ownership phrases, verbs, adjectives, enumerated values, quantities, and containment relationships.

**Suggestion:** Prepare a phrase-extraction table with a unique ID for each phrase, the extracted text, and its source location.

**Answer:** Yes we have prepared a table containing all of it (we are missing the highlights but we think it is okay since we have the source and the table with unique IDs).

---

### Q32: Who are the two team members, and what were their contributions?

The Phase 1 guide requires the team members and their contributions to be identified.

Please provide:
- Team Member 1: Name and contribution.
- Team Member 2: Name and contribution.

**Suggestion:** Describe actual contributions, such as SRS analysis, brainstorming, class identification, relationship analysis, UML modeling, report preparation, or review. Do not claim work that was not performed.

**Answer:**
1. Shamim Alidoosti
2. Amirmasoud Mohammadian
Both contributed in all of the stages together through `Google Meet` call.

---

### Q33: Have we prepared the classification table?

The Phase 1 guide expects extracted phrases to be classified into modeling categories.

The classification codes are:

| Code | Classification |
|---|---|
| C | Class |
| A | Attribute |
| V | Attribute Value |
| AS | Association |
| AG | Aggregation |
| AC | Association Class |
| I | Inheritance |

The classification table should include:
- Phrase ID.
- Extracted phrase.
- Classification result.
- Applicable classification rule.

It should also show which class owns each attribute and which attribute a value belongs to.

**Suggestion:** Prepare a complete classification table before finalizing the UML diagram. Include justifications for synonyms, removed phrases, and inferred concepts.

**Answer:** Yes we have prepared it.

---

### Q34: Have we recorded the actual LLM activity and team decisions?

The Phase 1 guide requires the use of LLMs to be documented where applicable, including the prompts and the team's decisions.

The record should distinguish between:
- Suggestions accepted by the team.
- Suggestions modified by the team.
- Suggestions rejected by the team.
- Decisions made independently by the team.

**Suggestion:** Maintain a short activity log containing the prompt, relevant response, team decision, and justification. Do not present an LLM suggestion as an established SRS requirement.

**Answer:** Yes we have recorded it.

---

### Q35: What is the current state of our Phase 1 deliverable?

Please identify which of the following components are already prepared:

1. Domain information collection and source identification.
2. Assumptions separated from explicit SRS requirements.
3. Brainstorming evidence and extracted phrases.
4. Classification table.
5. Final candidate class list.
6. Class attributes and attribute ownership.
7. Relationships and multiplicities.
8. Complete UML domain class diagram.
9. Inspection and review checklist.
10. Final report formatting and consistency review.

The guide expects an inspection section that checks concept coverage, relationships and multiplicities, technical concepts, attributes, naming, attribute types, and the absence of operations.

**Suggestion:** Use this question to establish exactly what remains to be completed before moving to the next project phase.

**Answer:** 
8. Missing (we are going to generate it in the next step)


---

# End of Questionnaire

Once all questions have been answered, the team can use the responses to:

1. Finalize the domain classes.
2. Remove unnecessary or unsupported classes.
3. Finalize attribute ownership.
4. Define all relationships and multiplicities.
5. Complete the classification table.
6. Update the UML domain class diagram.
7. Complete the inspection and review section.
8. Verify consistency between the SRS, classification table, diagram, and report.

**Important:** Every final decision should be identified as one of the following:

- Explicitly required by the SRS.
- A team modeling decision.
- An assumption made because the SRS does not specify the detail.

Do not silently treat assumptions or modeling preferences as explicit system requirements.