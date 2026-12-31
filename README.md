# **LBC Transformation Brain: Plaud to repository**
This repository holds the small helper script that your own Claude scheduled task uses to send meeting transcripts to the Transformation Brain. Each person runs their own task with their own Plaud and Google Calendar connections. Only this repository is shared.

## **What it does**

1. Your task looks at your Plaud recordings from the last 48 hours.
2. It matches each one to a calendar event (start within 10 minutes) **and only continues if the invite title starts with** <code>LBCT</code> (during the pilot, TEST also works). All other recordings are skipped and their transcripts are never opened.
3. For matching recordings it sends the title, time, attendees (with their responses) and the transcript to the Brain's import script.
4. The script classifies the meeting, files the transcript in the program repository on the Shared Drive, and adds a row to the meeting index.

You do not need to do anything after setup except name your invites correctly and record.

## **Rules that always apply**

- Only invites that start with LBCT are processed. Use it only for program meetings that are meant to be captured.
- Never record HR conversations, appraisals, recruitment, health topics, or meetings of employee representatives. Do not put LBCT in those invites.
- Tell participants. Add this line to the invite description (wording to be confirmed by legal): "This meeting is recorded and transcribed to track program decisions, actions and milestones, not to assess individuals."
- Add guests through the calendar invite. Only people who accepted count as attendees.
- Do not edit this repository. It runs inside everyone's task. Ask the maintainer to change it.
- Your task must not commit, push or create branches. If you see claude/ branches appear in this repository, tell the maintainer.
- Recordings longer than 3 hours are skipped for now. Long recordings take several minutes to process and use more of your Claude usage.

## **Before you start, you need:**

[ ] A Claude plan with scheduled tasks / Claude Code on the web, and your organization's scheduled-tasks setting turned on (ask your Claude admin if you cannot see "New task").

[ ] A GitHub account in the organization with read access to this repository, and GitHub connected to your Claude account.

[ ] A Plaud account in the Team workspace. Use your work account, not a personal one.

[ ] Your Plaud account linked to your Claude. See <code>claude.com/marketplace/plugins/plaud</code>

[ ] Google Calendar on your work account and linked to your Claude. See <code>https://claude.com/marketplace/plugins/google-calendar</code>

[ ] The web app URL and your key, from the maintainer through the password manager.

[ ] A row for you in the People register (email, home function, program yes/no, C-level yes/no). Ask the maintainer (Harald Eversmann)

## **Setup (about 20 minutes)**

**1. Connectors**

At <code>claude.ai/customize/connectors</code>, connect **Plaud** and **Google Calendar** with your own accounts. 

**2. Create a personal environment**

At <code>claude.ai/code</code>, open the environment selector under the message box and choose New environment.

**Name:** LBC Brain <your name>

**Network access:** Limited, with Allow package managers ticked.

**Allowed domains, one per line:**

<code>script.google.com</code>

<code>script.googleusercontent.com</code>

Environment variables, one per line:

<code>SCRIPT_URL=https://script.google.com/macros/s/AKfycbyoIgROdnd4Ue4SCncuVQzPEe5vTIWUPDI-BC6Hlz-mWItRazGk24Bb71sjkvFtjzin/exec</code>

<code>WEBHOOK_SECRET=<your key, ask Harald Eversmann></code>

Anyone who can use an environment can read its variables. Keep this one personal: do not share it with the organization.

**3. Create the scheduled task**

At <code>claude.ai/code/routines</code>, click **New task** (choose Cloud if asked).

**Name:** LBC Transformation Brain (your name).

**Instructions:** paste the prompt from PROMPT.md in this repository, completely.

**Repository:** select this repository.

**Cloud environment:** select the environment from step 2.

**Connectors (Advanced settings, Connectors tab):** remove what you want to remove, but keep at least **Plaud** and **Google Calendar**.

**Trigger:** choose Schedule, any preset (for example weekly), then click Create.

On the task page, switch the task off. You will start it by hand first.

**4. First run**

Make a short Plaud recording (30 seconds) during scheduled Google calendar event named <code>LBCT | My first run</code> that you created for yourself.

On the task page, click Run now and open the run from History.

Read the summary. You should see: 1 in scope, 1 sent, and a result such as dry_run or proposed with a folder.

Ask the maintainer to confirm in the Import log that your run arrived.

Whether the Brain is in dry-run (nothing filed) or live is set centrally by the maintainer. You cannot change it.

**5. Turn on the schedule**

(Only after the maintainer confirms your first run)

Open the task menu, choose Edit, and in the trigger row select Custom.

Enter (every hour at 7 minutes past, 09:07 to 19:07, Monday to Friday, Amsterdam time):

<code>CRON_TZ=Europe/Amsterdam 7 9-19 * * 1-5</code>

Click Save changes and switch the task on.

## **Naming your invites**

**Naming convention:** <code>LBCT | <forum or topic> | <milestone IDs><code>

Examples: <code>LBCT | SteerCo | M-01</code>, <code>LBCT | Data platform design | M-07</code>, <code>LBCT | Weekly program check-in</code>.

Use the exact forum name for steering forums (for example <code>SteerCo</code>), so the meeting is recognized as tactical.

Leave the date out of the title. It is added automatically.

Do not put names, sensitive topics, or the level in the title.

Meetings without a calendar invite cannot be classified. Create the invite before you start recording.

## **What happens to your recording**

The script sets the level and column itself, from who accepted:

| Meeting categorization| Rule                                                                            |
|:----------------------|:--------------------------------------------------------------------------------|
| Strategic             | At least one accepted C-level attendee, excluding the CDO                       |
| Tactical              | No C-level attendee who accepted, and the title matches a named steering forum  |
| Operational           |  Everything else                                                                |
| Internal function (1 of 6)     |  Program attendees from one function (or none)                                  |
| Cross-functional      |  Program attendees from several functions                                       |
| Stakeholder           |  Anyone outside the program is an accepted attendee                             |


Files go to the program repository on the Shared Drive, by column, function and level (for example <code>01 Internal functions / 00 Program team / 03 Operational</code>). Meetings it cannot classify go to <code>00 Unclassified</code>.

Statuses you may see in your summary: <code>proposed</code> (filed), <code>needs_review</code> (filed, but someone must check, for example an attendee is not in the register), <code>duplicate</code> (already processed), <code>rejected</code> (title or data not accepted), <code>dry_run</code> (checked, nothing filed).

## **Troubleshooting**

| What you see                                                | What to do                                                                                                                                                                |   |
|:-------------------------------------------------------------|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---|
| Your recording was not picked up                            | Check: invite title starts with LBCT, a single event starts within 10 minutes of the recording, the recording is less than 48 hours old, and it was not already processed |   |
| unauthorized                                                | Your key is wrong or was replaced. Ask the maintainer for the current one                                                                                                 |   |
| stale request                                               | The helper script was changed or the session clock is off. Do not edit the helper; tell the maintainer                                                                    |   |
| 403, ENOTFOUND or "host not allowed"                        | Check the two allowed domains in your environment                                                                                                                         |   |
| The run finished but a Plaud or Calendar tool seems missing | Your organization may require approval for that tool. Open the run and read the transcript. Ask your Claude admin                                                         |   |
| "Too long (over 3 hours)"                                    | recordings longer than 3 hours are skipped for now. Long recordings take several minutes to process and use more of your Claude usage.                                                                                               |   |
| The task stopped running                                    | Your GitHub connection may have lapsed. Reconnect it. Tasks skip runs for up to 72 hours and then turn off                                                                |   |
| A run waits for permission                                  | Open the run from the task page and read what it asks. Do not approve anything you do not understand, and tell the maintainer                                             |   |

## **Privacy and security**
The task reads all your Plaud recordings and your calendar. The prompt limits what it opens and sends, but you are responsible for only using <code>LBCT</code> for meetings that are meant to be captured.
Transcripts are processed by Claude, stored in Plaud, and filed in the program repository. Legal and data protection review: [status and link].
Report mistakes right away (a wrong recording filed, a key shared). The maintainer can remove files and replace keys.

## **Support**

Ask Harald Eversmann. Do not paste keys, URLs, transcripts or attendee lists in tickets or chats.

**Changelog**
1.0: first version (pilot).
