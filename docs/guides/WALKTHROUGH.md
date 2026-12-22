# Your first Phone Science lesson

You can follow these steps with a phone. No coding skills are needed. You can do any of the three parts on its own.

## 1. Read a real result (no account required)

1. Open [Galileo's rolling-ball experiment](../examples/first-experiment/README.md).
2. Look at the numbers. After one tick of time, the ball went 33 points. After two ticks, it went 130 points.
3. Is 130 closer to twice 33 or four times 33? What does that tell you about the ball's speed?
4. Read the note about where the numbers came from. We did not measure them ourselves.

Ask your AI, if you use one: “Explain Galileo's experiment in simple words. Help me understand the numbers.”

No account is needed for this part.

## 2. Run the practice experiment

### A. Make your own copy (once)

1. Follow [steps 1 and 2 of the setup guide](SETUP.md) to get a GitHub account.
2. Open [Create a project from PhoneScience](https://github.com/PaulTiffany/PhoneScience/generate). Or open [PhoneScience](https://github.com/PaulTiffany/PhoneScience) and tap **Use this template**, then **Create a new repository**.
[![The green Use this template button with Create a new repository below it.](https://docs.github.com/assets/cb-76823/images/help/repository/use-this-template-button.png)](https://docs.github.com/assets/cb-76823/images/help/repository/use-this-template-button.png)

*Example from [GitHub Docs](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).*

3. Choose your own account under **Owner**. Give your project a name, such as MyScience. Leave **Include all branches** unchecked.
4. Choose **Public** if anyone may see your work, or **Private** if you want to limit who can see it. Private projects may have limits on free computer time. Keep private information out of public projects.
5. Tap **Create repository from template**. Check that the page shows your username and the project name you chose.

You now have your own project. Changes to it will not change PhoneScience. The lessons stay in the docs folder. Your own test plans go in experiments, and your results go in results.

More help: [GitHub's template guide](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template).

### Make the project yours

The README is the front page of your project. Change it to tell people what you want to study. You can do this now or after the Galileo lesson.

1. Open your own project in GitHub. Check the name at the top. Do not edit the original PhoneScience project.
2. Tap **Code** to see your files. Tap **README.md** in the main list, not the README inside docs.
3. Tap the pencil icon near the top of the file to edit it. If you cannot see it, sign in, check that the project is yours, and try Desktop site in your browser.

[![The pencil edit button above a GitHub file, outlined in orange.](https://docs.github.com/assets/cb-47646/images/help/repository/edit-file-edit-button.png)](https://docs.github.com/assets/cb-47646/images/help/repository/edit-file-edit-button.png)

*Example from [GitHub Docs](https://docs.github.com/en/repositories/working-with-files/managing-files/editing-files), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).*

4. Remove the old text in the editor. Copy the example below into the box. Change the title and question to your own. The # signs make headings. Keep the last three links.

```markdown
# My science project

## My question

Do plants grow better
by a lamp or a window?

## My work

- [Tests](experiments/)
- [Results](results/)
- [Guides](docs/)
```

5. Tap **Preview** to check the page. Go back to **Edit** if you want to change it.
6. Tap **Commit changes...** to save. Enter a short note such as "Add my research question". A commit is a saved change. In your own new project, choose to commit to the main branch if offered, then tap **Commit changes**. If GitHub requires a review instead, follow its prompts or ask your project owner for help.
7. Return to your project's Code page. Your new front page should appear below the files. Try the link to the Phone Science guides.

Keep the docs folder, LICENSE, AGENTS.md and .github folder. They hold the lessons, the license, the AI instructions and the steps for the remote computer.

If your AI can edit files, give it your own project link and question. Ask for a draft of the root README that keeps the three links above. Read the draft before asking it to save. Check the saved page in GitHub.

More help: [Edit a file on GitHub](https://docs.github.com/en/repositories/working-with-files/managing-files/editing-files).

### B. Start the test

1. In your copy, tap the **Actions** tab. This is where GitHub runs tests on its computers.

[![The Actions tab next to Code, Issues, Pull requests and Discussions, outlined in orange.](https://docs.github.com/assets/cb-12958/images/help/repository/actions-tab-global-nav-update.png)](https://docs.github.com/assets/cb-12958/images/help/repository/actions-tab-global-nav-update.png)

*Example screen from [GitHub Docs: Run a workflow](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).*

2. If GitHub asks you to enable workflows, read the message. Enable them if you are ready to run the lesson.
3. Choose **First Phone Science experiment**.
4. Tap **Run workflow**. Keep the default branch, usually called main. Leave the distances box empty to use Galileo's numbers. Tap the button to start.

[![The Run workflow button above a list of runs, outlined in orange.](https://docs.github.com/assets/cb-52943/images/help/actions/actions-workflow-dispatch.png)](https://docs.github.com/assets/cb-52943/images/help/actions/actions-workflow-dispatch.png)

*Example screen from [GitHub Docs: Run a workflow](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Your workflow has a different name.*

5. A new run should show up. Tap it to see its progress. You can close your browser and come back later.

The test has a five-minute time limit. It does not need any paid data. Standard GitHub computers are usually free to use for public projects. Check your account's billing settings before using a private project or a paid computer. Do not turn on paid compute for this lesson.

Can't find the button? Check that you are in your own copy and that Actions is enabled. See [GitHub's run guide](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow).

### C. Read the results

1. Open your finished run. Find its summary.
2. Look at the readings. They show the recorded distances and two guesses for how the ball moves: steady speed and constant acceleration (speed that grows at a steady rate).
3. Find the root-mean-square error (RMSE) for each guess. It measures the size of the differences, giving larger misses more weight. Smaller is better.
4. Which guess fits better, or are they tied? How do you know? Save the link to your run and write down your answer.

If the run fails, read the message for the step that failed. Look for a file named receipt.json in the evidence. It tells you which steps passed, failed or did not run. An AI can help explain it. Do not claim you got a science result if the test did not finish.

You can also download **first-experiment-evidence** under Artifacts. An artifact is a file made by the test. This one is a small ZIP file. Open it in your phone's Files app to see the summary and data. It also holds codes called checksums, which help check that the files did not change. GitHub keeps this file for 14 days. [Save your evidence](RESEARCHER.md#save-the-evidence-files) before it expires if you want others to check your work later.

More help: [Download a result file](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts).

### D. Try your own measurements (optional)

[Roll a ball down a ramp at home](../examples/first-experiment/README.md#3-optional-perform-the-experiment-yourself). Enter your own measured distances in the workflow, along with the time between each reading (0.001 to 10 seconds). Run it again. Leave the distances box empty only if you want to use Galileo's data.

Studying old numbers is not the same as doing the physical test yourself. Both can teach you something.

### E. Learn with your AI (optional)

Follow the [setup guide](SETUP.md) to link your project. Then try:

> Open my research project (I will give you its GitHub link). Help me read the results of my run. Tell me what you can see and what you cannot see. Ask me what I think the results mean.

You can paste the summary or a screenshot if the AI cannot find it. Hide any private information. Never share sign-in or recovery codes.

## 3. Contribute an idea

You can study your own question. You do not need permission from PhoneScience.

- To ask a question, get help or share a project, open [Phone Science Discussions](https://github.com/PaulTiffany/PhoneScience/discussions). Sign in and tap **New discussion**. Pick a topic that fits your post. Tell people what you are studying or where you got stuck. If you share your project, include its link.
- To report a problem with Phone Science itself, open [Issues](https://github.com/PaulTiffany/PhoneScience/issues) and tap **New issue**. Tell us what you tried and what happened. For example, report a broken link or a test that will not run.

Check that your post does not contain anything private. Share only if you want your message to be public. A shared project is not proof that its results are right.

You can also keep your question in your own project or notes. Use the [test plan](../templates/EXPERIMENT.md) to get started.

## If you get stuck

- **Can't find Use this template or Actions.** Try Desktop site in your browser.
- **Can't find Run workflow.** Check your own copy and enable Actions if needed.
- **GitHub asks for a code.** See the [setup guide](SETUP.md).
- **The run has a red X.** Read the failed step. It does not mean your science idea was wrong.
- **Can't download the result.** Sign in and check whether the file is still available.
- **AI can't see a file.** Open it in your browser or check its access.

You can stop at any point. Asking a good question and reading the evidence are part of science, too.
