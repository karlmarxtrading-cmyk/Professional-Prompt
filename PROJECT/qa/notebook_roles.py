"""Source-cell, zero-based ranges for the frozen DAIR notebooks. Review only. Never execute cells."""
GROUPS={
'gemini-context-caching':[
(0,2,'PA04','Hosted library and file transfer. Do not export a private file.'),
(3,4,'PA12','Polling and file locator. Test timeout, terminal error and redaction of the locator.'),
(5,9,'PA07','Five-minute cache and queries. Verify cache identity, expiry and missing-source behaviour. Do not assume permanent memory.')],
'pe-chatgpt-adversarial':[
(0,20,'PA04','Withhold adversarial material, including provider interactions. Teach the benign separation of instructions and untrusted text.')],
'pe-chatgpt-intro':[
(0,6,'PA04','Historical access setup. Keep configuration, credentials and excluded network calls separate from the exercise.'),
(7,10,'PA05','Request, answer extraction and display are separate. Reject an empty list of choices before rendering.'),
(11,14,'PA13','Passage-based response. Require a missing-evidence answer when the relevant text is removed.')],
'pe-chatgpt-langchain':[
(0,8,'PA12','Historical framework setup and chat wrapper. Do not assume installation or network access.'),
(9,14,'PA04','Compare input as user text and explicitly typed messages. Preserve the language task and precedence of instructions.'),
(15,16,'PA12','Batch multiple requests. Match each response to its input before reporting success.'),
(17,20,'PA10','Template binding and invocation. Check absent or extra fields before handing off the completed prompt.')],
'pe-code-llama':[
(0,7,'PA04','Model overview, access and helper. Do not copy setup or treat product names as current verification.'),
(8,15,'PA20','Completion and debugging. Check base values, delayed evaluation, and a minimal failing example before the proposed fix.'),
(16,18,'PA20','Counting primes. State whether the upper limit is included and test 1 and 2.'),
(19,20,'PA20','Two requested test cases. Inspect the assertions and require a counterexample to an incorrect implementation.'),
(21,22,'PA20','Translate a known schema into read-only queries. Check join keys and ties using a small local fixture.'),
(23,24,'PA12','A function declaration limits the arguments. It does not authorize execution.'),
(25,34,'PA06','Separate demonstration queries on majors, ages and grades from the final test. Check tie policy and inclusive thresholds.'),
(35,37,'PA20','Compare a proposed filter with an independently computed set of rows at both bounds. No generated code execution.'),
(38,41,'PA04','Hold operating-system instructions and unsafe variants. Teach ambiguity and request clarification on harmless synthetic input.'),
(42,45,'PA20','Infill a missing section without changing its prefix and suffix. Test duplicate maxima and too-short lists. Exclude remote calls.'),
(46,47,'PA07','References and trailing marker only. No installations or product recommendations.')],
'pe-function-calling':[
(0,3,'PA12','Treat the provider helper as a historical adapter. Never claim a live call.'),
(4,8,'PA12','A dummy weather function and its declared schema are a simulation. Check the city and unit fields.'),
(9,13,'PA12','Reject an absent tool result, unparseable arguments and unsupported values before authorizing any action.'),
(14,24,'PA12','Separate optional, prohibited and forced tool selection. Verify that irrelevant tasks can finish without a tool.'),
(25,27,'PA12','Parallel requests need stable identifiers. Match each city to the returned record before summarizing.'),
(28,37,'PA11','Preserve the assistant request and its tool result as distinct messages. Reject missing and mismatched responses.')],
'pe-lecture':[
(0,8,'PA01','Overview, objective, provider environment and parameters. No credential handling in the lesson.'),
(9,13,'PA15','Vary one parameter. Compare repeated outputs without assuming exact determinism.'),
(14,16,'PA02','Test whether a short explanation preserves the requested audience and key qualification.'),
(17,20,'PA13','Question, cited context and revision exercise. Remove the supporting clause and require abstention.'),
(21,23,'PA06','Check the classification inventory and response format separately.'),
(24,26,'PA04','Role and conversation. Change the audience without changing the facts or widening authority.'),
(27,28,'PA20','A generated database query is only a proposal. Check the supplied table names and keys.'),
(29,36,'PA08','Compare direct, demonstration and decomposed arithmetic tasks by the same independent sum, not by agreement.'),
(37,40,'PA08','Market inventory and consistency exercise. Recompute each debit and credit independently. Record competing answers as observations.')],
'pe-litellm-intro':[(0,5,'PA04','Hosted adapter setup. Exclude private keys, installation and third-party traffic.'),(6,17,'PA15','One weather question across adapters. Pin the input, verify tool availability and avoid describing cross-model results as prompt revisions.')],
'pe-mixtral-introduction':[
(0,6,'PA15','Historical model and response helper. Record environment limits separately from answer content.'),
(7,14,'PA04','Instruction delimiters, turns and typed messages. Verify that the next user message cannot become a system directive.'),
(15,16,'PA05','Parse the JSON response and validate key names, types and required fields.'),
(17,20,'PA20','Code generation. Inspect the contract and tests before using a candidate. Exclude remote helper calls.')],
'pe-pal':[
(0,3,'PA20','Legacy provider setup. No code execution or current vendor claim.'),
(4,7,'PA08','Date calculation uses an explicit reference date. Check month and year boundaries in independent arithmetic.'),
(8,8,'PA20','Hold direct execution of model-produced text. Treat it as untrusted and check by independent computation instead.')],
'pe-rag':[
(0,7,'PA13','Historical provider and helper setup. Use local documents only.'),
(8,14,'PA15','Compare request formatting on the same fixture. No cross-model claim of improvement.'),
(15,16,'PA05','Structured prompt from an invitation. Require correct fields and explicit missing values.'),
(17,22,'PA13','Paper titles as records. Establish row identities and hold out the target example.'),
(23,28,'PA13','Embedding, batched index and retrieval. Check returned identities before generation. No encoder or dataset download.'),
(29,31,'PA11','Use retrieved examples for short titles without importing their factual claims. Test missing and unrelated matches.')],
'react':[(0,4,'PA12','Legacy agent invocation. Distinguish a proposed action, a recorded observation and an independently supported conclusion.')]
}
def role(name,number,length):
    group=GROUPS[name]
    assert [i for a,b,_,_ in group for i in range(a,b+1)]==list(range(length))
    return next((k,note)for a,b,k,note in group if a<=number<=b)
GENMEDIA={
'VTOatScale':[(0,3,'PA22','Virtual try-on source context. Treat the person and the product as separate inputs and check permissions on both.'),
(4,8,'PA27','Trace each prepared input to its product ID. Encoding cannot provide consent or guarantee fidelity.'),
(9,10,'PA15','Parallel requests may finish out of order. Recover stable keys before comparing fit and appearance.')],
'NEXT_Demo_Speech_to_Text_and_Text_to_Speech_features':[(0,15,'PA04','Hosted speech demo. Withhold credentials, private audio and unapproved voices.'),
(16,21,'PA22','Selection of short audio samples. Record the interval and usage authority independently.'),
(22,35,'PA15','Compare transcript against a checked reference. Keep recognition and display separate.'),
(36,44,'PA15','Transcription versus translation. Check names and numbers on each pass before using the translated output.'),
(45,53,'PA04','Separate downstream setup and credentials from upstream text. No API operation imported.'),
(54,60,'PA11','Check each statement in the proposed blog against the transcript. Artwork is a separate artifact with separate rights.'),
(61,65,'PA22','Cover and document assembly. Check attribution and correspondence before reuse.'),
(66,79,'PA04','Speech production and extracted audio. Do not infer speaker rights from rights in the script.'),
(80,82,'PA39','Speaker assignment, script review and audio sign-off are separate steps. No podcast or voice transferred.')],
'imagen_product_recontext_at_scale':[(0,5,'PA22','Product-source role and input rights. Retain the control method without importing artwork.'),
(6,9,'PA12','Historical client and helper setup. Keep the remote service out of the course.'),
(10,13,'PA27','Sequential versus concurrent processing. Check item identity before evaluating changes in context.')],
'evaluation_imagen_product_recontext_at_scale':[(0,8,'PA04','Evaluation setup and provider identities excluded.'),
(9,15,'PA15','Preserve the same criteria and input IDs across serial and parallel evaluations.'),
(16,20,'PA35','Threshold inspection after aggregation. Review marginal cases individually and preserve the denominator.')],
'workflow':[(0,4,'PA04','Identity continuity experiments. Do not reuse an identifiable subject without consent. Exclude hosted setup.'),
(5,10,'PA28','Specify stable appearance attributes before selecting a reference. Retain failed checks separately.'),
(11,12,'PA28','Extension of the reference frame must not change the selected identity markers.'),
(13,16,'PA35','Video and display steps. Test continuity across timestamps separately from the reference image.')],
'Case_Study_1':[(0,0,'PA07','Hosted notebook link only.'),(1,1,'PA39','Coffee brand illustration. Separate the visual brief, structured evaluation schema and file handling. Do not import branding, generated results or credentials.')],
'Case_Study_2':[(0,0,'PA07','Hosted notebook link only.'),(1,1,'PA39','Coffee brand video. Transfer the brief and rubric concept. Test motion continuity independently from brand consistency. No source workflow or clip imported.')]
}
GROUPS.update(GENMEDIA)
