# Do your own research

You have your own project on GitHub. Now use it to study a question that matters to you. If you need a project, [make one first](WALKTHROUGH.md#a-make-your-own-copy-once).

## 1. Ask a question

Write down what you want to learn. Think of a test that could change your mind. Start small.

Your project has a folder called experiments. Put a plan for each test there. The [experiment plan](../templates/EXPERIMENT.md) can help you.

### Save a new plan

1. Open your own project. Tap **Code**, then **experiments**.
2. Tap **Add file**, then **Create new file**. If the button is hidden, try Desktop site in your browser.
3. Name the file, such as `plant-light.md`. Write your question and plan in the box. You can paste a draft from your AI.
4. Preview your work. Tap **Commit changes...**, write a short note about what you saved, and confirm. See the [front page editing steps](WALKTHROUGH.md#make-the-project-yours) for help.

Before a test, agree on what to measure and what a fair test looks like. Set limits on time, data and cost. Write down where the data come from, their units, and how to get the same data again. Check that you have the right to use them.

There are two ways to start:

- **Explore:** Look at data or try a new idea. You may not know what to expect.
- **Test a prediction:** Write down a prediction, why you expect it, how you will measure it, what would count against it, and any cutoffs for judging the result. You must approve this plan before running the test.

An AI can suggest a prediction. It is not an approved test until you approve those details. Do not turn an old exploratory result into a planned test after the fact.

### Find data for your test

You do not need to own the data to study it. Start with a trusted source, such as a research team's data page, a public archive or a government science agency.

- **Your own data:** Save small files in your project if it is safe to share them.
- **Data on GitHub:** Ask your AI or teammate to link to a fixed version using a Git submodule. This is a link to another project at a saved version. You do not need to copy its files into your project.
- **Data in a science archive:** Ask the remote computer to fetch only the files it needs. You do not need to download them to your phone.

Write down who made the data, the source link, the version, the units and the rules for using it. Many data sets have a DOI, a lasting link you can use to cite the source. Public access does not always mean you can copy or share the data.

Ask your AI to check that the computer used the right files. It can compare a file's hash (a code made from its bytes) with the expected code. If the file changed or is missing, do not quietly use a new one. Record the problem. A new version may need a new test plan.

You do not need to learn Git commands to begin.

### Make a fair test

Think about what else could explain the result. How many readings do you need? How well can you measure them? Could you compare with another test or check your idea on new data? Ask your AI or a person who knows the subject for help. Write down what you have already seen before making a new prediction. A saved plan is not proof that you had not seen the results.

Check safety and data rights first. If your work involves people, animals, risky materials or private data, get the right help and any needed consent or approval before you start. Phone Science does not give you permission to do unsafe research.

## 2. Run your test

Your plan tells the computer what you want to do. It may still need code to run. You can ask an AI or teammate to write the code and set up a workflow (the steps the remote computer follows). Keep the code and plan in your project.

Try asking an AI:

> Read AGENTS.md in my research project and my experiment plan. Help me choose the smallest useful test. Explain what the computer will do and what it will cost. Show me the plan and any file changes before I approve them.

1. Check the plan and changes to the code. Ask for an explanation if you do not understand a step. Check data rights, privacy, and costs.
2. When the test is ready, open **Actions**, choose the right workflow and tap **Run workflow**. Choose the version of the project you want to test. See the [first lesson](WALKTHROUGH.md#b-start-the-test) for help.
3. Open the run and save its link. Check the saved code version (commit) in the results. You can close your browser while the computer works.

Keep private data and secret codes out of public projects. Check your free computer time and any charges before running a private project. If AI cannot run a test for you, use GitHub in your browser.

## 3. Read what happened

Open the run summary and any result files. Check that the computer got the right data and ran the steps you planned. Look at the numbers, units, tables and plots. Check any groups or other checks in your plan.

Did the test finish? Did it answer your question? These are two different things. A green check does not mean your idea was right. A red X does not mean your idea was wrong.

If you cannot find the evidence, ask for the missing file or error message. Do not accept a made-up answer in its place.

## 4. Keep a record

Open the results folder in your project. Create a new file, just as you did for your plan. Use the [result record](../templates/RECEIPT.md) if it helps.

Write down:

- Which plan and saved code version you used, and the run link.
- Which data you used and what checks passed or failed.
- What you measured, with units, and where to find the evidence.
- What you learned, what you still do not know, and whether your test supports or goes against your prediction.
- What changed from your plan, and what may affect the result.
- How AI helped, if you used it, and how you checked its work.

If the test failed to run or the evidence is too weak to answer the question, say so. Keep results that go against your guess. Save useful evidence before temporary files expire. Keep small files others need to check your work, as long as you have the right to share them.

### Save the evidence files

A link to a run is useful, but GitHub may delete its result files after a few days. Save the small files that support your findings.

1. Open the finished run. Under **Artifacts**, tap the name of the evidence file. For the Galileo lesson, it is **first-experiment-evidence**.
2. Open the downloaded ZIP file in your phone's Files app. Extract its contents. Check for summary.md, receipt.json and SHA256SUMS. A completed Galileo test also has results.json.
3. Check that the files are safe to share. Do not upload secrets, private data or files you do not have the right to share.
4. Open your own GitHub project. Tap **Code**, then **results**. Make a folder for this run: tap **Add file**, then **Create new file**. Give it a name like `run-12345/README.md`, using the number in your run link. Put the run link in that file and save it.
5. Open the new folder. Tap **Add file**, then **Upload files**. Pick the evidence files from your phone. If the buttons are hidden, try Desktop site in your browser. Do not replace files from an old run.
6. Tap **Commit changes**. Open the saved files in GitHub. Put the link to the folder and the original run in your test record.

If you cannot upload from your phone, keep the original ZIP file in a safe place. An AI with the right access may help save it. Tell it not to change the files. If you only copy some text, say that you saved a copy of the text, not the original evidence files.

The SHA256SUMS file lists codes that can help check if the saved files match the originals. Ask an AI or teammate to check the codes. A matching code does not prove the science is right.

## 5. Decide what to do next

Do you need another test? If so, write down why. If you change the test plan, save a new version. If you change a planned prediction test, approve the new plan before running it. Keep the old results.

It is fine to stop. More tests are not always better.

For advanced research, see the [full research method](../PHONE_SCIENCE.md) and [maintainer guide](MAINTAINER.md).
