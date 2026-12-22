# Set up Phone Science on your phone

You can read public research without an account. To run your own test, you will need a GitHub account. GitHub is a website that can store your work and run tests for you.

You do not need to install coding tools or buy an AI plan for the first lesson.

## 1. Get a GitHub account

1. Open your phone's web browser, such as Chrome or Safari.
2. Go to [github.com/signup](https://github.com/signup). If you have an account, [sign in](https://github.com/login).
3. Choose a name you are happy to share in public. Follow the steps to set up a free account and check your email.
4. Tap your profile picture to find your username. Write it down. Keep your password private.

You do not need the GitHub app. If you cannot see a button, turn your phone sideways or look for **Desktop site** in your browser menu.

More help: [GitHub's account guide](https://docs.github.com/en/get-started/onboarding/getting-started-with-your-github-account).

## 2. Keep your account safe (2FA)

GitHub requires two-factor authentication (2FA) for people who contribute code. It helps protect your account by asking for a second sign-in check. You may also see the term MFA.

If you already have 2FA set up on GitHub, skip to step 3.

### A. Get an authenticator app

An authenticator app makes a six-digit code that changes about every 30 seconds.

You only need one app. If you do not already have one, use these links to install **Google Authenticator**, published by Google LLC:

- **Android (Samsung, Pixel and others):** [Google Play — Install](https://play.google.com/store/apps/details?id=com.google.android.apps.authenticator2).
- **iPhone or iPad:** [Apple App Store — Get](https://apps.apple.com/us/app/google-authenticator/id388497605).

You can also use [Microsoft Authenticator](https://www.microsoft.com/en-us/security/mobile-authenticator-app) or another trusted app that makes time-based codes. You do not need to buy an app.

Open the app after installing it. Follow its welcome steps. Google Authenticator can be used without signing into a Google account.

### B. Link the app to GitHub on the same phone

1. In your browser, open [GitHub's password and authentication settings](https://github.com/settings/security). Sign in if asked.
2. Find **Two-factor authentication**. Tap **Enable two-factor authentication**. If asked to choose a method, choose the authenticator app.
3. GitHub shows a QR code. Since you are using the same phone, tap **setup key** below the QR code. Copy the key that GitHub gives you.

[![GitHub's QR code screen. The setup key link below the hidden QR code is outlined in orange.](https://docs.github.com/assets/cb-48626/images/help/2fa/ghes-3.8-and-higher-2fa-wizard-app-click-code.png)](https://docs.github.com/assets/cb-48626/images/help/2fa/ghes-3.8-and-higher-2fa-wizard-app-click-code.png)

*Example screen from [GitHub Docs](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/configuring-two-factor-authentication), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use your own setup key, not an example.*

4. Switch to Google Authenticator. Tap **+**, then **Enter a setup key** (or the option to add a key by hand).
5. For the account name, enter **GitHub** and your username. Paste the key you copied into the key field. Choose **Time based** if asked, then tap **Add**. If you use another app, its buttons may have different names.
6. Find the new GitHub entry in the app. It will show a six-digit code.
7. Switch back to your browser. Type that code into GitHub's **Verify the code from the app** box. If the code expires, use the new one from the app.

### C. Save your backup codes

1. When GitHub shows your recovery codes, download them.
2. Keep a copy somewhere safe that you can reach even if you lose your phone. A secure password manager or a private paper copy works.
3. Tap **I have saved my recovery codes** to finish. Add a backup sign-in method if offered.

**Keep your password, setup key, QR code, six-digit codes and recovery codes private.** Never send them to an AI or post them online. Enter them only in your trusted authenticator or the official sign-in page.

If a six-digit code does not work, check that you chose the GitHub entry, try a fresh code, and make sure your phone uses automatic date and time.

More help: [GitHub's 2FA guide](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/configuring-two-factor-authentication), [Google Authenticator help](https://support.google.com/accounts/answer/1066447), and [recover a lost GitHub account](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/recovering-your-account-if-you-lose-your-2fa-credentials).

## 3. Choose whether to use AI

You can [go right to the lesson](WALKTHROUGH.md) and use only your browser. If you want an AI to help, follow the steps for ChatGPT or Claude below.

To link an AI, first [make your own research project](WALKTHROUGH.md#a-make-your-own-copy-once). Then return here. You can skip AI setup if the option is missing.

## 4. Link ChatGPT to GitHub (optional)

1. Open ChatGPT and go to **Settings**.
2. Find **Plugins** (sometimes called Apps or Connectors). Choose GitHub and tap Connect.
3. GitHub will ask you to sign in and allow access. Check that you are using the right account. Complete any 2FA steps yourself.
4. Choose your own research project. Give access only to the projects you want the AI to use.
5. Return to ChatGPT.

Try this message. Replace USERNAME with your GitHub name and PROJECT-NAME with the name you chose:

> Read README.md in my GitHub project USERNAME/PROJECT-NAME. Tell me the title and give me a link. Do not change anything.

Open the link to check the answer. If the AI cannot read the file, see section 6.

Some versions of ChatGPT can read files but cannot change them or run tests. Do not assume your AI has those powers.

More help: [ChatGPT and GitHub](https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt) and [ChatGPT account security](https://help.openai.com/en/articles/7967234-managing-multi-factor-authentication-mfa).

## 5. Link Claude to GitHub (optional)

1. Open a Claude chat.
2. Look for **Add from GitHub** in the + menu, or look for GitHub in the connector settings.
3. Follow the GitHub sign-in steps. Choose only the projects you want Claude to read.
4. Add the link to your own research project. Ask Claude to read README.md and explain it.

Claude may be able to read files without being able to change them or run tests. Use the browser if it cannot do something. You do not need Claude Code for the first lesson.

More help: [Claude and GitHub](https://support.claude.com/en/articles/10167454-use-the-github-integration) and [Claude connectors](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities).

## 6. Need help?

- **I cannot find a button.** Turn on Desktop site in your browser.
- **GitHub asks for a code.** Finish step 2 on GitHub. Do not send the code to your AI.
- **AI cannot find my project.** Check the name and your [GitHub app settings](https://github.com/settings/installations).
- **AI cannot read even a public file.** Open the file in your browser. Try linking the AI again in its settings.
- **AI can read but cannot make changes.** Use the [browser steps to edit a file](WALKTHROUGH.md#make-the-project-yours) or ask a trusted helper.
- **AI asks for a password or a secret code.** Do not share it. Sign in on the official site yourself.

You can remove an AI's access without deleting your work. Check the AI's settings and your GitHub app settings.

Anyone may see a public GitHub project. Keep private files, personal information and secret codes out of it. Ask the owner before giving AI access to someone else's private work. Check the AI's data settings before sharing private research.

**You are ready when you can sign in and open your project.** [Try the first lesson](WALKTHROUGH.md).
