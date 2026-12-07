"use strict";

const LABELS = ["conformance", "bot:issue"];

function validateDrafts(drafts) {
  if (!Array.isArray(drafts)) throw new Error("Issue drafts must be a JSON array");
  const titles = new Set();
  for (const draft of drafts) {
    if (!draft || typeof draft.title !== "string" || !draft.title.trim() ||
        typeof draft.body !== "string" || !draft.body.trim()) {
      throw new Error("Each issue draft must have a nonempty title and body");
    }
    if (titles.has(draft.title)) throw new Error(`Duplicate draft title: ${draft.title}`);
    titles.add(draft.title);
  }
}

async function publish({
  github, owner, repo, drafts, log = console.log,
  sleep = ms => new Promise(resolve => setTimeout(resolve, ms)),
}) {
  validateDrafts(drafts);
  if (drafts.length === 0) {
    log("No failed cases to publish.");
    return;
  }

  const existing = await github.paginate(github.rest.issues.listForRepo, {
    owner, repo, state: "open", per_page: 100,
  });
  const byTitle = new Map();
  for (const issue of existing) {
    if (issue.pull_request) continue;
    const matches = byTitle.get(issue.title) || [];
    matches.push(issue);
    byTitle.set(issue.title, matches);
  }
  for (const draft of drafts) {
    if ((byTitle.get(draft.title) || []).length > 1) {
      throw new Error(`Multiple open issues have the exact title: ${draft.title}`);
    }
  }

  for (const label of LABELS) {
    try {
      await github.rest.issues.getLabel({ owner, repo, name: label });
    } catch (error) {
      if (error.status !== 404) throw error;
      await github.rest.issues.createLabel({
        owner, repo, name: label, color: label === "conformance" ? "1d76db" : "ededed",
      });
      await sleep(1100);
    }
  }

  for (const draft of drafts) {
    const issue = (byTitle.get(draft.title) || [])[0];
    if (!issue) {
      const created = await github.rest.issues.create({
        owner, repo, title: draft.title, body: draft.body, labels: LABELS,
      });
      await sleep(1100);
      log(`Created issue #${created.data.number}: ${draft.title}`);
      continue;
    }
    const issue_number = issue.number;
    const comments = await github.paginate(github.rest.issues.listComments, {
      owner, repo, issue_number, per_page: 100,
    });
    const names = new Set(issue.labels.map(label => typeof label === "string" ? label : label.name));
    const missing = LABELS.filter(label => !names.has(label));
    if (missing.length) {
      await github.rest.issues.addLabels({ owner, repo, issue_number, labels: missing });
      await sleep(1100);
    }
    if (comments.some(comment => comment.body === draft.body)) {
      log(`Unchanged comment already exists on #${issue_number}: ${draft.title}`);
    } else {
      await github.rest.issues.createComment({ owner, repo, issue_number, body: draft.body });
      await sleep(1100);
      log(`Commented on #${issue_number}: ${draft.title}`);
    }
  }
}

module.exports = { publish, validateDrafts };
